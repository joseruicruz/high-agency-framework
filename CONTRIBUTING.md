# Contributing

Open an issue before a change that alters role ownership, Track/Rigor semantics, artifact lifecycle, safety boundaries, or model tiers. Routine fixes and clearer wording can go directly to a pull request.

Run before submitting:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 /path/to/plugin-creator/scripts/validate_plugin.py .
claude plugin validate .
```

Every framework behavior change should add or update a routing or behavioral contract case. Avoid adding a stage, artifact, teammate, or always-on rule when a narrower capability method solves the observed problem.
