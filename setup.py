"""
setup.py — Package configuration for mimo-chat-cli
===================================================
Install as a command-line tool:
    pip install -e .
Then run from anywhere:
    mimo-chat
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read long description from README
here = Path(__file__).parent
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="mimo-chat-cli",
    version="1.0.0",
    author="MiMo Creator",
    author_email="creator@example.com",
    description="Terminal chatbot powered by Xiaomi MiMo AI — streaming, colorful, and intuitive",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/mimo-chat-cli",
    license="MIT",
    python_requires=">=3.8",

    # All Python files in the repo
    py_modules=["main"],
    packages=find_packages(exclude=["examples*", "tests*"]),

    install_requires=[
        "openai>=1.14.0",
        "rich>=13.7.0",
        "python-dotenv>=1.0.0",
        "prompt_toolkit>=3.0.43",
    ],

    extras_require={
        "dev": [
            "pytest>=7.0",
            "black>=23.0",
            "ruff>=0.1.0",
        ],
    },

    entry_points={
        "console_scripts": [
            # After `pip install -e .` you can run `mimo-chat` directly
            "mimo-chat=main:main",
        ],
    },

    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Communications :: Chat",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Terminals",
    ],

    keywords="xiaomi mimo ai chatbot cli terminal streaming gpt openai",

    project_urls={
        "Bug Tracker": "https://github.com/yourusername/mimo-chat-cli/issues",
        "Documentation": "https://github.com/yourusername/mimo-chat-cli#readme",
        "Source": "https://github.com/yourusername/mimo-chat-cli",
    },
)
