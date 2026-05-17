#!/usr/bin/env python3
"""
examples/streaming_demo.py
==========================
Demo lengkap streaming responses dari Xiaomi MiMo API.

Menampilkan:
  1. Basic streaming — cetak token saat diterima
  2. Streaming dengan Rich live display
  3. Streaming dengan progress bar
  4. Streaming dan simpan ke file

Cara jalankan:
    cd mimo-chat-cli
    pip install -r requirements.txt
    cp .env.example .env   # isi MIMO_API_KEY
    python examples/streaming_demo.py
"""

import os
import sys
import time

# Allow running from examples/ directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from dotenv import load_dotenv
from openai import OpenAI

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.live import Live
    from rich.text import Text
    from rich.rule import Rule
    from rich.progress import Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
    HAS_RICH = True
    console = Console()
except ImportError:
    HAS_RICH = False
    console = None

# ── Load environment variables ────────────────────────────────────────────────
load_dotenv()

API_KEY  = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
MODEL    = os.getenv("MIMO_MODEL",    "MiMo-7B-RL")

if not API_KEY:
    print("ERROR: MIMO_API_KEY not set. Copy .env.example to .env and add your key.")
    sys.exit(1)


# ── OpenAI client ─────────────────────────────────────────────────────────────
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


# ╔═══════════════════════════════════════════════════════════╗
# ║  DEMO 1 — Basic Streaming (no dependencies)              ║
# ╚═══════════════════════════════════════════════════════════╝

def demo_basic_streaming(prompt: str) -> str:
    """
    Simplest possible streaming implementation.
    Tokens are printed to stdout as they arrive, with no buffering.

    Args:
        prompt: The question to ask MiMo.

    Returns:
        The complete response as a string.
    """
    print("\n── Demo 1: Basic Streaming ──────────────────────────────")
    print(f"Prompt: {prompt}\n")
    print("Response (streaming): ", end="", flush=True)

    full_text = ""
    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise AI assistant."},
            {"role": "user",   "content": prompt},
        ],
        max_tokens=512,
        temperature=0.7,
        stream=True,
    )

    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta and delta.content:
            print(delta.content, end="", flush=True)
            full_text += delta.content

    print("\n")  # newline after stream ends
    return full_text


# ╔═══════════════════════════════════════════════════════════╗
# ║  DEMO 2 — Rich Live Display                              ║
# ╚═══════════════════════════════════════════════════════════╝

def demo_rich_streaming(prompt: str) -> str:
    """
    Stream into a Rich Live panel — text grows inside a box
    as tokens arrive.

    Args:
        prompt: The question to ask MiMo.

    Returns:
        The complete response as a string.
    """
    if not HAS_RICH:
        print("Rich not installed — skipping Demo 2. (pip install rich)")
        return ""

    console.print()
    console.print(Rule("Demo 2: Rich Live Streaming", style="bright_cyan"))
    console.print(f"[dim]Prompt:[/dim] {prompt}\n")

    full_text = ""
    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user",   "content": prompt},
        ],
        max_tokens=512,
        temperature=0.7,
        stream=True,
    )

    with Live(
        Panel("", title="[bold bright_magenta]MiMo[/bold bright_magenta]", border_style="bright_cyan"),
        console=console,
        refresh_per_second=20,
    ) as live:
        for chunk in stream:
            delta = chunk.choices[0].delta
            if delta and delta.content:
                full_text += delta.content
                live.update(
                    Panel(
                        full_text,
                        title="[bold bright_magenta]MiMo[/bold bright_magenta]",
                        border_style="bright_cyan",
                    )
                )

    console.print()
    return full_text


# ╔═══════════════════════════════════════════════════════════╗
# ║  DEMO 3 — Streaming with Token Counter                   ║
# ╚═══════════════════════════════════════════════════════════╝

def demo_streaming_with_metrics(prompt: str) -> dict:
    """
    Stream a response while measuring:
      - Time to first token (TTFT)
      - Total tokens received
      - Tokens per second
      - Total elapsed time

    Args:
        prompt: The question to ask MiMo.

    Returns:
        Dict with metrics: ttft, total_tokens, tokens_per_second, elapsed.
    """
    if HAS_RICH:
        console.print()
        console.print(Rule("Demo 3: Streaming with Metrics", style="bright_cyan"))
        console.print(f"[dim]Prompt:[/dim] {prompt}\n")
    else:
        print("\n── Demo 3: Streaming with Metrics ──")
        print(f"Prompt: {prompt}\n")

    full_text    = ""
    token_count  = 0
    first_token  = True
    start_time   = time.perf_counter()
    ttft         = 0.0

    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a precise and concise assistant."},
            {"role": "user",   "content": prompt},
        ],
        max_tokens=512,
        temperature=0.3,
        stream=True,
    )

    if HAS_RICH:
        console.print("[bold]Response:[/bold] ", end="")

    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta and delta.content:
            if first_token:
                ttft = time.perf_counter() - start_time
                first_token = False

            token_count += 1
            full_text   += delta.content

            if HAS_RICH:
                console.print(delta.content, end="")
            else:
                print(delta.content, end="", flush=True)

    elapsed = time.perf_counter() - start_time
    tps     = token_count / elapsed if elapsed > 0 else 0

    if HAS_RICH:
        console.print("\n")
        console.print(
            f"  [dim]Time to first token:[/dim] [cyan]{ttft*1000:.0f} ms[/cyan]\n"
            f"  [dim]Total tokens:       [/dim] [cyan]{token_count}[/cyan]\n"
            f"  [dim]Tokens per second:  [/dim] [cyan]{tps:.1f} tok/s[/cyan]\n"
            f"  [dim]Total elapsed:      [/dim] [cyan]{elapsed:.2f} s[/cyan]\n"
        )
    else:
        print(f"\n\nMetrics:")
        print(f"  Time to first token: {ttft*1000:.0f} ms")
        print(f"  Total tokens:        {token_count}")
        print(f"  Tokens per second:   {tps:.1f} tok/s")
        print(f"  Total elapsed:       {elapsed:.2f} s")

    return {
        "ttft": ttft,
        "total_tokens": token_count,
        "tokens_per_second": tps,
        "elapsed": elapsed,
        "text": full_text,
    }


# ╔═══════════════════════════════════════════════════════════╗
# ║  DEMO 4 — Stream & Save to File                          ║
# ╚═══════════════════════════════════════════════════════════╝

def demo_stream_to_file(prompt: str, output_file: str = "streaming_output.md") -> str:
    """
    Stream a response and simultaneously write it to a Markdown file.

    Args:
        prompt:      The question to ask MiMo.
        output_file: Path to the output file.

    Returns:
        The complete response.
    """
    if HAS_RICH:
        console.print()
        console.print(Rule("Demo 4: Stream & Save to File", style="bright_cyan"))
        console.print(f"[dim]Prompt:[/dim] {prompt}")
        console.print(f"[dim]Saving to:[/dim] [cyan]{output_file}[/cyan]\n")
    else:
        print(f"\n── Demo 4: Stream & Save — output: {output_file} ──")
        print(f"Prompt: {prompt}\n")

    full_text = ""
    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user",   "content": prompt},
        ],
        max_tokens=768,
        temperature=0.7,
        stream=True,
    )

    with open(output_file, "w", encoding="utf-8") as f:
        # Write header
        f.write(f"# MiMo Streaming Output\n\n")
        f.write(f"**Prompt:** {prompt}\n\n")
        f.write("**Response:**\n\n")

        for chunk in stream:
            delta = chunk.choices[0].delta
            if delta and delta.content:
                token = delta.content
                full_text += token
                f.write(token)          # write to file as it streams
                f.flush()               # ensure it's persisted immediately

                if HAS_RICH:
                    console.print(token, end="")
                else:
                    print(token, end="", flush=True)

    if HAS_RICH:
        console.print(f"\n\n  [green]✓ Saved to {output_file}[/green]\n")
    else:
        print(f"\n\nSaved to {output_file}\n")

    return full_text


# ╔═══════════════════════════════════════════════════════════╗
# ║  MAIN                                                    ║
# ╚═══════════════════════════════════════════════════════════╝

def main() -> None:
    if HAS_RICH:
        console.print(
            Panel(
                "[bold bright_magenta]🌊  MiMo Streaming Demo[/bold bright_magenta]\n"
                "[dim]Exploring streaming capabilities of Xiaomi MiMo API[/dim]",
                border_style="bright_magenta",
                padding=(0, 2),
            )
        )
    else:
        print("\n" + "=" * 60)
        print("  MiMo Streaming Demo — Xiaomi MiMo API")
        print("=" * 60)

    # Demo 1 — Basic streaming
    demo_basic_streaming(
        "In two sentences, what is the main advantage of streaming API responses?"
    )

    # Demo 2 — Rich live panel
    demo_rich_streaming(
        "Write a haiku about artificial intelligence."
    )

    # Demo 3 — Metrics
    metrics = demo_streaming_with_metrics(
        "Explain the difference between supervised and unsupervised learning."
    )

    # Demo 4 — Stream to file
    demo_stream_to_file(
        "List 5 creative use cases for a small language model like MiMo-7B.",
        output_file="mimo_streaming_demo.md",
    )

    if HAS_RICH:
        console.print(
            "[bold green]✓ All demos complete![/bold green]\n"
            "[dim]Check [cyan]mimo_streaming_demo.md[/cyan] for the saved output.[/dim]\n"
        )
    else:
        print("All demos complete! Check mimo_streaming_demo.md for saved output.")


if __name__ == "__main__":
    main()
