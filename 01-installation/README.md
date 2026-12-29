# FastAPI Installation

This example shows how to install FastAPI with `uv` in a virtual environment
and verify the installed package.

## Prerequisites

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/)

## Setup

From this directory, create the environment and install the project dependencies:

```bash
uv sync
```

FastAPI was added to this project with (the `standard` extra includes common defaults like the FastAPI CLI and `uvicorn`):

```bash
uv add "fastapi[standard]"
```

## Verify the installation

Run [main.py](./main.py):

```bash
uv run python main.py
```

This prints the installed FastAPI version, for example:

```text
FastAPI version: 0.115.x
```
