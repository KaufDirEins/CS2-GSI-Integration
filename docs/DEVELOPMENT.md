# Development

## Local Checks

```powershell
python -m compileall custom_components tests
python -m unittest discover -s tests
```

The unittest command runs the pure core tests everywhere. Home Assistant smoke tests are skipped
when the Home Assistant test dependencies are not installed.

To run the full test suite:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Test Focus

The current tests cover pure CS2 GSI Integration core behavior:

- GSI delta merge
- derived state
- bomb timer availability
- spectated player separation
- event detection
- token validation
- CFG generation
- config flow smoke behavior
- options flow smoke behavior
- webhook token handling

## Style

- Keep CS2 parsing logic in `core/`.
- Keep Home Assistant APIs in platform files.
- Entity properties must read memory only and perform no I/O.
- Use `entry.runtime_data` for runtime state.
- Use `async_forward_entry_setups`, not deprecated per-platform setup forwarding.
