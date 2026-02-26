## Cursor Cloud specific instructions

### Project overview

This is a Python AI automation agent (`ai-automation-agent/`) that uses the OpenAI GPT API. No web server, database, or Docker containers are required. See `ai-automation-agent/README.md` for full documentation.

### Development environment

- **Python virtual environment** lives at `ai-automation-agent/.venv/`
- All commands should be run from the `ai-automation-agent/` directory with the venv activated: `source .venv/bin/activate`
- The `.env` file (copied from `env.example`) must contain a valid `OPENAI_API_KEY` for the agent to produce real responses; without it, the app handles errors gracefully and tests still pass

### Running commands

| Task | Command (from `ai-automation-agent/`) |
|---|---|
| Run app | `python main.py` |
| Run tests | `PYTHONPATH=src pytest tests/ -v` |
| Format check | `black --check src/ tests/ main.py` |
| Lint (flake8) | `flake8 src/ tests/ main.py` |
| Lint (pylint) | `pylint src/ main.py` |
| Type check | `mypy src/` |
| Sort imports | `isort --profile black src/ tests/ main.py` |
| Diagnostics | `python check_setup.py` |

### Gotchas

- `python3.12-venv` system package must be installed (`sudo apt-get install -y python3.12-venv`) before creating the virtual environment
- The `check_setup.py` diagnostic script reports `python-dotenv` as "NOT INSTALLED" due to using `__import__("python_dotenv")` instead of `__import__("dotenv")`; this is a known false negative — the package works correctly
- isort reports a pre-existing formatting issue in `src/services/openai_client.py` (missing blank line between third-party and local imports)
- Tests that call the OpenAI API are designed to pass even without a valid API key (they check for `None` response gracefully)
