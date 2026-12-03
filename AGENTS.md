# Instructions for Coding Agents

## Project

Unprotected Left Turn is a small Python desktop game: the player attempts to turn across three lanes of oncoming traffic, trying to build a consecutive-success streak without crashing. Each successful turn increases traffic difficulty; a crash resets the streak and difficulty.

## Setup and Running

- Use Python 3.10 or newer. The game uses Tkinter from the Python standard library; ensure Tkinter is available in your Python installation (`python -m tkinter`).
- From the repository root, create and activate a virtual environment if desired:

  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```

- Install the test dependency with `python -m pip install pytest`.
- Start the game with `python leftturn.py`.
- Run the tests from the repository root with `python -m pytest -q`. The tests exercise game logic without opening a Tkinter window.

## Project Layout

- `leftturn.py` contains the Tkinter game, traffic simulation, collision checks, and streak/difficulty logic.
- `tests/test_leftturn.py` contains pytest coverage for core game behavior.
- `README.md` describes the game, controls, setup, and gameplay.

Keep this guide and the README consistent with the actual code and test commands.

## Conventions

- Follow PEP 8, use `snake_case` for functions and variables, and retain type annotations in the game code.
- Write tests in `tests/` with filenames matching `test_*.py` and test functions named `test_*`.
- Prefer focused tests of observable behavior. Keep the tests runnable without a display where practical.
- Use short imperative commit subjects, for example `Add traffic spawn tests`.

## Preserve

- Keep the three-lane oncoming traffic, unprotected left-turn gameplay, consecutive-success counter, crash reset, and increased traffic difficulty as core game behavior unless the project owner requests a change.
- Preserve existing tests when changing behavior; add or update focused tests to cover intentional changes.
- Do not commit virtual environments, Python bytecode, pytest caches, or other generated files.