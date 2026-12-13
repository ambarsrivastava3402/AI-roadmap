# A.1 Setup

Status: in progress (started 2026-12-14)

## Starting point

- macOS, Homebrew installed, VS Code installed.
- `python3` is the system Python 3.9.6 at `/usr/bin/python3`. The plan needs 3.11 or newer.
- The `code` shell command for VS Code is not installed.

## Concepts

- macOS ships its own `python3` for system tools. Leave it alone and install a newer one next to it with Homebrew.
- Which Python runs is decided by `PATH`: the shell uses the first `python3` it finds. `which python3` shows which one that is.
- A script is a text file ending in `.py`. `python3 file.py` runs it top to bottom; there is no `main` method or compile step as in Java.

## Try it

1. Install Python 3.11+ and confirm with `python3 --version`.
2. Create `projects/prerequisites/hello.py` that prints "Hello, AI engineer".
3. Run it from the terminal.

## Result

(to fill in)
