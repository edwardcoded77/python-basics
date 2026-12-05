# Python Basics

## Install uv

This project uses [uv](https://docs.astral.sh/uv/) to manage its Python version and dependencies. Install uv using the instructions for your operating system in the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

For example, on Windows with PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Set up the project

From the project directory, run:

```sh
uv sync
```

This creates a virtual environment and installs the dependencies recorded in `uv.lock`. Run a script with:

```sh
uv run python main.py
```
