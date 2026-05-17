#!/usr/bin/env python3
"""
MiMo Chat CLI — Terminal chatbot powered by Xiaomi MiMo AI
===========================================================
Dibuat untuk Xiaomi MiMo Orbit 100T Creator Program

Features:
  - Streaming responses (real-time output)
  - Conversation history management
  - Syntax highlighting for code blocks
  - Colorful terminal UI using Rich
  - Slash commands: /help /clear /exit /save /history /model /system
  - Save chat history to Markdown file
  - Configurable via .env file

Usage:
    python main.py
    python main.py --model MiMo-7B-RL
    python main.py --system "You are a Python expert"
    python main.py --no-stream
"""

import os
import sys
import re
import json
import argparse
import datetime
from typing import Optional

# ── Third-party imports ─────────────────────────────────────────────────────
try:
    from dotenv import load_dotenv
except ImportError:
    print("[ERROR] python-dotenv not installed. Run: pip install python-dotenv")
    sys.exit(1)

try:
    from openai import OpenAI, APIConnectionError, AuthenticationError, RateLimitError
except ImportError:
    print("[ERROR] openai not installed. Run: pip install openai")
    sys.exit(1)

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.syntax import Syntax
    from rich.markdown import Markdown
    from rich.prompt import Prompt
    from rich.rule import Rule
    from rich.table import Table
    from rich import print as rprint
    from rich.live import Live
    from rich.spinner import Spinner
except ImportError:
    print("[ERROR] rich not installed. Run: pip install rich")
    sys.exit(1)

try:
    from prompt_toolkit import prompt as pt_prompt
    from prompt_toolkit.history import InMemoryHistory
    from prompt_toolkit.auto_suggest import AutoSuggestFromHistory
    from prompt_toolkit.styles import Style as PtStyle
    HAS_PROMPT_TOOLKIT = True
except ImportError:
    HAS_PROMPT_TOOLKIT = False

# ── Load .env file ───────────────────────────────────────────────────────────
load_dotenv()

# ── Constants ────────────────────────────────────────────────────────────────
MIMO_BASE_URL   = os.getenv("MIMO_BASE_URL",   "https://api.xiaomimimo.com/v1")
MIMO_MODEL      = os.getenv("MIMO_MODEL",      "MiMo-7B-RL")
MIMO_MAX_TOKENS = int(os.getenv("MIMO_MAX_TOKENS", "2048"))
MIMO_TEMPERATURE = float(os.getenv("MIMO_TEMPERATURE", "0.7"))
DEFAULT_SYSTEM  = os.getenv(
    "MIMO_SYSTEM_PROMPT",
    "You are a helpful, friendly, and knowledgeable AI assistant powered by "
    "Xiaomi MiMo. You excel at coding, reasoning, and explaining complex topics "
    "clearly. When showing code, always use proper markdown code blocks with "
    "language specification."
)

APP_VERSION = "1.0.0"
APP_NAME    = "MiMo Chat CLI"

# ── Rich console ─────────────────────────────────────────────────────────────
console = Console()


# ╔══════════════════════════════════════════════════════════════════╗
# ║                    HELPER FUNCTIONS                              ║
# ╚══════════════════════════════════════════════════════════════════╝

def get_api_key() -> str:
    """Retrieve API key from env, or prompt user if missing."""
    key = os.getenv("MIMO_API_KEY", "").strip()
    if not key:
        console.print(
            "\n[yellow]⚠  MIMO_API_KEY not found in environment.[/yellow]\n"
            "   Set it in your [cyan].env[/cyan] file or as an environment variable.\n"
        )
        key = Prompt.ask("[bold cyan]  Enter your MiMo API key[/bold cyan]", password=True)
        if not key:
            console.print("[red]✗ No API key provided. Exiting.[/red]")
            sys.exit(1)
    return key


def build_client(api_key: str) -> OpenAI:
    """Create an OpenAI-compatible client pointing at MiMo API."""
    return OpenAI(
        api_key=api_key,
        base_url=MIMO_BASE_URL,
    )


def render_message(role: str, content: str) -> None:
    """
    Render a chat message to the terminal.
    Automatically detects and syntax-highlights code blocks.
    """
    if role == "user":
        prefix = Text(" You  ▶  ", style="bold bright_cyan")
        console.print()
        console.print(prefix, end="")
        console.print(content, style="bright_white")
        console.print()

    elif role == "assistant":
        console.print()
        console.print(Text(" MiMo ▶  ", style="bold bright_magenta"), end="")

        # Parse content: split by fenced code blocks
        parts = split_code_blocks(content)
        first = True
        for part_type, part_text in parts:
            if part_type == "text":
                lines = part_text.split("\n")
                for i, line in enumerate(lines):
                    indent = "          " if not first or i > 0 else ""
                    if line.strip():
                        console.print(f"{indent}{line}", style="white")
                    elif i > 0:
                        console.print()
                first = False

            elif part_type == "code":
                lang, code = part_text
                if not first:
                    console.print()
                try:
                    syntax = Syntax(
                        code.strip(),
                        lang or "text",
                        theme="monokai",
                        line_numbers=True,
                        padding=(0, 2),
                        background_color="default",
                    )
                    console.print("         ", end="")
                    console.print(syntax)
                except Exception:
                    console.print(f"         ```{lang}", style="dim")
                    console.print(f"         {code}", style="green")
                    console.print("         ```", style="dim")
                first = False

        console.print()


def split_code_blocks(text: str) -> list:
    """
    Split text into alternating text and code-block parts.
    Returns list of tuples: ('text', str) or ('code', (lang, code))
    """
    pattern = r"```(\w*)\n?(.*?)```"
    parts   = []
    last    = 0

    for match in re.finditer(pattern, text, re.DOTALL):
        start, end = match.span()
        # Text before code block
        if start > last:
            parts.append(("text", text[last:start]))
        lang = match.group(1) or "text"
        code = match.group(2)
        parts.append(("code", (lang, code)))
        last = end

    # Remaining text after last code block
    if last < len(text):
        parts.append(("text", text[last:]))

    return parts if parts else [("text", text)]


def print_divider() -> None:
    """Print a styled horizontal divider."""
    console.print(Rule(style="dim bright_black"))


def print_header(model: str) -> None:
    """Print the application banner / header."""
    console.clear()
    banner = (
        f"[bold bright_magenta]🤖  {APP_NAME}[/bold bright_magenta]  "
        f"[dim]v{APP_VERSION}[/dim]\n"
        f"   [dim]Powered by Xiaomi MiMo  ·  Model:[/dim] "
        f"[bold cyan]{model}[/bold cyan]"
    )
    console.print(
        Panel(
            banner,
            border_style="bright_magenta",
            padding=(0, 2),
        )
    )
    console.print(
        "  [dim]Type your message and press [bold]Enter[/bold] to chat.[/dim]\n"
        "  [dim]Use [bold cyan]/help[/bold cyan] to see available commands.[/dim]\n"
    )
    print_divider()


def print_help() -> None:
    """Print help table with all available slash commands."""
    table = Table(
        title="📖  Available Commands",
        border_style="bright_cyan",
        header_style="bold bright_cyan",
        show_lines=True,
    )
    table.add_column("Command",     style="bold yellow",  no_wrap=True)
    table.add_column("Description", style="white")

    commands = [
        ("/help",               "Show this help message"),
        ("/clear",              "Clear the screen and reset conversation history"),
        ("/exit  or  /quit",    "Exit the application"),
        ("/save [filename]",    "Save chat history to a Markdown file"),
        ("/history",            "Display current conversation history"),
        ("/model [name]",       "Show current model or switch to a different model"),
        ("/system [prompt]",    "View or update the system prompt"),
        ("/tokens",             "Show approximate token usage info"),
    ]
    for cmd, desc in commands:
        table.add_row(cmd, desc)

    console.print()
    console.print(table)
    console.print()


def save_chat(history: list, filename: Optional[str] = None) -> str:
    """
    Save conversation history to a Markdown file.
    Returns the filename used.
    """
    if not filename:
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"mimo_chat_{ts}.md"

    # Ensure .md extension
    if not filename.endswith(".md"):
        filename += ".md"

    lines = [
        f"# MiMo Chat — {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
        f"**Model:** {MIMO_MODEL}  \n",
        f"**Total messages:** {len([m for m in history if m['role'] != 'system'])}\n\n",
        "---\n\n",
    ]

    for msg in history:
        if msg["role"] == "system":
            lines.append(f"> **System:** {msg['content']}\n\n")
        elif msg["role"] == "user":
            lines.append(f"### 🧑 You\n\n{msg['content']}\n\n")
        elif msg["role"] == "assistant":
            lines.append(f"### 🤖 MiMo\n\n{msg['content']}\n\n")
        lines.append("---\n\n")

    with open(filename, "w", encoding="utf-8") as f:
        f.writelines(lines)

    return filename


def display_history(history: list) -> None:
    """Print a compact view of the conversation history."""
    msgs = [m for m in history if m["role"] != "system"]
    if not msgs:
        console.print("[dim]  No conversation history yet.[/dim]\n")
        return

    console.print(f"\n  [bold]Conversation history[/bold] [dim]({len(msgs)} messages)[/dim]\n")
    for i, msg in enumerate(msgs, 1):
        role_str  = "[bold bright_cyan]You[/bold bright_cyan]"  if msg["role"] == "user" \
               else "[bold bright_magenta]MiMo[/bold bright_magenta]"
        preview   = msg["content"].replace("\n", " ")[:80]
        ellipsis  = "…" if len(msg["content"]) > 80 else ""
        console.print(f"  [dim]{i:2}.[/dim] {role_str}: {preview}{ellipsis}")
    console.print()


def estimate_tokens(history: list) -> int:
    """Very rough token estimate: ~4 characters per token."""
    total_chars = sum(len(m["content"]) for m in history)
    return total_chars // 4


# ╔══════════════════════════════════════════════════════════════════╗
# ║                  STREAMING CHAT FUNCTION                         ║
# ╚══════════════════════════════════════════════════════════════════╝

def stream_chat(client: OpenAI, history: list, model: str) -> str:
    """
    Send the conversation to MiMo API with streaming enabled.
    Prints tokens as they arrive; returns the full response string.
    """
    console.print(Text(" MiMo ▶  ", style="bold bright_magenta"), end="")

    full_response = ""
    in_code_block = False
    code_buffer   = ""
    code_lang     = ""

    try:
        stream = client.chat.completions.create(
            model=model,
            messages=history,
            max_tokens=MIMO_MAX_TOKENS,
            temperature=MIMO_TEMPERATURE,
            stream=True,
        )

        # ── Stream token by token ──────────────────────────────────
        buffer = ""  # accumulate to detect ``` boundaries

        for chunk in stream:
            delta = chunk.choices[0].delta
            if not delta or not delta.content:
                continue

            token = delta.content
            full_response += token
            buffer        += token

            # Flush buffer when we have newline or enough content
            while "\n" in buffer or len(buffer) > 60:
                if "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                else:
                    line, buffer = buffer, ""

                # Check for code block toggle
                stripped = line.strip()
                if stripped.startswith("```"):
                    if not in_code_block:
                        # Start of code block
                        in_code_block = True
                        code_lang = stripped[3:].strip() or "text"
                        code_buffer = ""
                        console.print()  # newline before code
                        console.print(f"         [dim]```{code_lang}[/dim]")
                    else:
                        # End of code block — render with syntax highlighting
                        in_code_block = False
                        try:
                            syntax = Syntax(
                                code_buffer.rstrip(),
                                code_lang,
                                theme="monokai",
                                line_numbers=True,
                                padding=(0, 2),
                                background_color="default",
                            )
                            console.print("         ", end="")
                            console.print(syntax)
                        except Exception:
                            console.print(f"         [green]{code_buffer}[/green]")
                        console.print("         [dim]```[/dim]")
                        code_buffer = ""
                        code_lang   = ""
                else:
                    if in_code_block:
                        code_buffer += line + "\n"
                        # Print code lines dim while streaming
                        console.print(f"         [dim]{line}[/dim]")
                    else:
                        indent = "          "
                        if line.strip():
                            console.print(f"{indent}{line}", style="white")
                        else:
                            console.print()

        # Flush any remaining buffer
        if buffer:
            if in_code_block:
                code_buffer += buffer
            else:
                indent = "          "
                for line in buffer.split("\n"):
                    if line.strip():
                        console.print(f"{indent}{line}", style="white")

        # Close unclosed code block
        if in_code_block and code_buffer:
            try:
                syntax = Syntax(
                    code_buffer.rstrip(),
                    code_lang or "text",
                    theme="monokai",
                    line_numbers=True,
                    padding=(0, 2),
                )
                console.print("         ", end="")
                console.print(syntax)
            except Exception:
                console.print(f"         [green]{code_buffer}[/green]")

        console.print()  # final newline

    except AuthenticationError:
        console.print(
            "\n[red]✗ Authentication failed![/red] "
            "Check your [cyan]MIMO_API_KEY[/cyan] in [cyan].env[/cyan].\n"
        )
        return ""

    except RateLimitError:
        console.print(
            "\n[yellow]⚠ Rate limit reached.[/yellow] "
            "Please wait a moment before sending another message.\n"
        )
        return ""

    except APIConnectionError as e:
        console.print(
            f"\n[red]✗ Connection error:[/red] {e}\n"
            "  Check your internet connection and that the API URL is correct.\n"
        )
        return ""

    except KeyboardInterrupt:
        console.print("\n[dim]  (Stream interrupted)[/dim]\n")
        return full_response

    except Exception as e:
        console.print(f"\n[red]✗ Unexpected error:[/red] {e}\n")
        return ""

    return full_response


def non_stream_chat(client: OpenAI, history: list, model: str) -> str:
    """
    Send message without streaming. Shows a spinner while waiting.
    Returns the response string.
    """
    try:
        with console.status("[bold bright_magenta]MiMo is thinking…[/bold bright_magenta]"):
            response = client.chat.completions.create(
                model=model,
                messages=history,
                max_tokens=MIMO_MAX_TOKENS,
                temperature=MIMO_TEMPERATURE,
                stream=False,
            )
        content = response.choices[0].message.content or ""
        render_message("assistant", content)
        return content

    except AuthenticationError:
        console.print(
            "\n[red]✗ Authentication failed![/red] "
            "Check your [cyan]MIMO_API_KEY[/cyan].\n"
        )
    except RateLimitError:
        console.print("\n[yellow]⚠ Rate limit reached.[/yellow] Please wait.\n")
    except APIConnectionError as e:
        console.print(f"\n[red]✗ Connection error:[/red] {e}\n")
    except Exception as e:
        console.print(f"\n[red]✗ Error:[/red] {e}\n")

    return ""


# ╔══════════════════════════════════════════════════════════════════╗
# ║                    SLASH COMMAND HANDLER                         ║
# ╚══════════════════════════════════════════════════════════════════╝

def handle_slash_command(
    cmd: str,
    history: list,
    model: str,
    system_prompt: str,
) -> tuple[bool, str, str]:
    """
    Process a slash command.

    Returns:
        (should_continue, updated_model, updated_system_prompt)
        should_continue = False means the caller should exit the loop.
    """
    parts  = cmd.strip().split(maxsplit=1)
    command = parts[0].lower()
    arg    = parts[1] if len(parts) > 1 else ""

    # ── /exit / /quit ─────────────────────────────────────────────
    if command in ("/exit", "/quit"):
        console.print("\n[bold bright_magenta]  Goodbye! Thanks for using MiMo Chat CLI 👋[/bold bright_magenta]\n")
        return False, model, system_prompt

    # ── /help ─────────────────────────────────────────────────────
    elif command == "/help":
        print_help()

    # ── /clear ────────────────────────────────────────────────────
    elif command == "/clear":
        # Keep only the system message
        history.clear()
        history.append({"role": "system", "content": system_prompt})
        print_header(model)
        console.print("  [green]✓ Conversation cleared.[/green]\n")

    # ── /save [filename] ─────────────────────────────────────────
    elif command == "/save":
        filename = save_chat(history, arg if arg else None)
        console.print(f"\n  [green]✓ Chat saved to:[/green] [bold cyan]{filename}[/bold cyan]\n")

    # ── /history ──────────────────────────────────────────────────
    elif command == "/history":
        display_history(history)

    # ── /model [name] ─────────────────────────────────────────────
    elif command == "/model":
        if arg:
            model = arg.strip()
            console.print(f"\n  [green]✓ Model switched to:[/green] [bold cyan]{model}[/bold cyan]\n")
        else:
            console.print(f"\n  [dim]Current model:[/dim] [bold cyan]{model}[/bold cyan]\n")

    # ── /system [prompt] ─────────────────────────────────────────
    elif command == "/system":
        if arg:
            system_prompt = arg.strip()
            # Update in history
            if history and history[0]["role"] == "system":
                history[0]["content"] = system_prompt
            else:
                history.insert(0, {"role": "system", "content": system_prompt})
            console.print(f"\n  [green]✓ System prompt updated.[/green]\n")
        else:
            current = history[0]["content"] if history and history[0]["role"] == "system" else "(none)"
            console.print(f"\n  [dim]System prompt:[/dim] {current}\n")

    # ── /tokens ───────────────────────────────────────────────────
    elif command == "/tokens":
        est = estimate_tokens(history)
        console.print(f"\n  [dim]Estimated tokens used:[/dim] [bold cyan]~{est:,}[/bold cyan]\n")

    else:
        console.print(f"\n  [yellow]⚠ Unknown command:[/yellow] [bold]{command}[/bold]  (use [cyan]/help[/cyan])\n")

    return True, model, system_prompt


# ╔══════════════════════════════════════════════════════════════════╗
# ║                       MAIN INPUT LOOP                            ║
# ╚══════════════════════════════════════════════════════════════════╝

def get_user_input() -> str:
    """
    Read a line of input from the user.
    Uses prompt_toolkit if available for enhanced UX (history, auto-suggest).
    Falls back to plain input() otherwise.
    """
    if HAS_PROMPT_TOOLKIT:
        style = PtStyle.from_dict({
            "prompt": "#00ffff bold",
        })
        try:
            return pt_prompt(
                " You  ▶  ",
                history=InMemoryHistory(),
                auto_suggest=AutoSuggestFromHistory(),
                style=style,
            ).strip()
        except (EOFError, KeyboardInterrupt):
            raise KeyboardInterrupt

    try:
        console.print(Text(" You  ▶  ", style="bold bright_cyan"), end="")
        return input().strip()
    except (EOFError, KeyboardInterrupt):
        raise KeyboardInterrupt


def main() -> None:
    """Entry point — parse args, initialise client, run chat loop."""

    # ── Argument parsing ──────────────────────────────────────────
    parser = argparse.ArgumentParser(
        description=f"{APP_NAME} — Terminal chatbot powered by Xiaomi MiMo",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Examples:\n"
               "  python main.py\n"
               "  python main.py --model MiMo-7B-RL\n"
               "  python main.py --system 'You are a Python expert'\n"
               "  python main.py --no-stream\n",
    )
    parser.add_argument("--model",     default=MIMO_MODEL,    help="Model name (default: MiMo-7B-RL)")
    parser.add_argument("--system",    default=DEFAULT_SYSTEM, help="System prompt")
    parser.add_argument("--no-stream", action="store_true",    help="Disable streaming mode")
    parser.add_argument("--version",   action="version",       version=f"{APP_NAME} {APP_VERSION}")
    args = parser.parse_args()

    model         = args.model
    system_prompt = args.system
    use_stream    = not args.no_stream

    # ── API key & client ──────────────────────────────────────────
    api_key = get_api_key()
    client  = build_client(api_key)

    # ── Conversation history ──────────────────────────────────────
    history: list[dict] = [{"role": "system", "content": system_prompt}]

    # ── Banner ────────────────────────────────────────────────────
    print_header(model)

    # ── Main loop ─────────────────────────────────────────────────
    while True:
        try:
            user_input = get_user_input()
        except KeyboardInterrupt:
            console.print("\n\n[bold bright_magenta]  Goodbye! 👋[/bold bright_magenta]\n")
            break

        # Skip empty input
        if not user_input:
            continue

        # ── Slash command? ────────────────────────────────────────
        if user_input.startswith("/"):
            should_continue, model, system_prompt = handle_slash_command(
                user_input, history, model, system_prompt
            )
            if not should_continue:
                break
            continue

        # ── Normal message ────────────────────────────────────────
        history.append({"role": "user", "content": user_input})

        if use_stream:
            console.print()
            response = stream_chat(client, history, model)
        else:
            response = non_stream_chat(client, history, model)

        # Store assistant response in history
        if response:
            history.append({"role": "assistant", "content": response})

        print_divider()


if __name__ == "__main__":
    main()
