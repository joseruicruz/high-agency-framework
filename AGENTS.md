# High Agency Framework repository guidance

- Treat `core/team.json`, `core/model-routing.json`, and `core/contracts/` as the runtime semantic source of truth.
- Keep Codex and Claude adapters behaviorally equivalent while respecting each host's native format.
- Do not add ceremony, an artifact, a mandatory gate, or a standing teammate without a demonstrated coordination, evidence, safety, or continuity need.
- Preserve the communication contract for a capable non-technical Product Manager in every teammate.
- Keep model routing to Deep (Sol/Opus) and Standard (Terra/Sonnet). Do not introduce Luna, Haiku, or a third tier.
- Installer changes must remain auditable, reversible, path-bounded, and tested against a temporary home directory.
- Update current design/runtime truth in place and add behavioral tests for material changes.
- Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` before completion.
