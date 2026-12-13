# A.1 Setup

Status: done (2026-12-14)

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

- `projects/prerequisites/hello.py` prints `Hello, AI engineers!` when run with `python3 hello.py`.
- `python3 --version` gives 3.12.16, resolved from `/opt/homebrew/opt/python@3.12/libexec/bin/python3`.

## Summary

- Homebrew installs Python as `python3.12` and does not take over the plain `python3` name, so the system 3.9.6 kept running until its `libexec/bin` folder was put first on `PATH` in `~/.zshrc`.
- `which python3` and `python3 --version` are the two checks for "which Python am I actually running".
- A mistyped command (`pyhton3`) gives `zsh: command not found`: that message is about the command name, not the script.
