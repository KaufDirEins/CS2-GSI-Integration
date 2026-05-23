# Contributing

Run checks before opening a pull request:

```powershell
python -m compileall custom_components tests
python -m unittest discover -s tests
```

Do not commit tokens, webhook IDs, Home Assistant secrets, or full logs with personal data.

