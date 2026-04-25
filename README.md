# EnvDoctor

**A `doctor` command for any project.**

EnvDoctor diagnoses common local setup problems: missing commands, missing
environment variables, missing files, busy ports, and Python version.

## Install

```bash
git clone https://github.com/debraj-m/envdoctor.git
cd envdoctor
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

Basic check:

```bash
envdoctor
```

Check env vars, ports, commands, and files:

```bash
envdoctor \
  --require-env OPENAI_API_KEY DATABASE_URL \
  --port 8000 \
  --command docker \
  --file .env
```

JSON output:

```bash
envdoctor --json
```

Use in CI:

```bash
envdoctor --require-env DATABASE_URL --fail-on-issue
```

## Local Checks

```bash
pip install -e .
python -m unittest discover -s tests
envdoctor --json
```

## Roadmap

- Project config file
- Node/Python version constraints
- Docker connectivity checks
- Database URL smoke checks
- README setup validation

## License

MIT. See [LICENSE](LICENSE).
