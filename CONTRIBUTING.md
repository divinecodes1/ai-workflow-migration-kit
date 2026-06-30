# Contributing

## Local workflow

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
make test
make lint
make typecheck
```

## Pull request checklist

- Tests added or updated
- Docs updated
- No secrets committed
- CLI still works
- API schema remains backward compatible where possible
