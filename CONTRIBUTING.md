# Contributing

Contributions are welcome, especially source adapters, scoring research, Chinese content templates and accessible visualizations.

1. Open an issue describing the problem and evidence.
2. Keep source adapters separate from analysis logic.
3. Add or update a sanitized fixture; never commit private feeds or credentials.
4. Run `python3 scripts/validate_project.py` and `python3 scripts/run_demo.py`.
5. Explain changes to the data contract in the pull request.

Analysis changes should preserve three boundaries: source facts versus inference, neutral core versus domain lens, and research score versus content score.
