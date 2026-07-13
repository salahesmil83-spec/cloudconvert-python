# SISA (SITR Intelligent Storage Analyzer) - scaffold

This repository branch `sisa-scaffold` contains a minimal, secure scaffold for SISA.

Quick start

- Install Poetry (https://python-poetry.org/)
- poetry install
- poetry run uvicorn src.sisa.app:app --reload --port 8000

Notes
- All sensitive fields are placeholders. Use GitHub Secrets or a Key Vault to store real credentials.
- To run the scaffold creation (creates missing files) but does not start analysis until you send the explicit gate command "ابدأ" see scripts/scaffold.py

Placeholders for Secrets
- SHOPIFY_API_KEY = "<GH_SECRET:SHOPIFY_API_KEY>"
- SHOPIFY_API_SECRET = "<GH_SECRET:SHOPIFY_API_SECRET>"
- COPILOT_API_KEY = "<GH_SECRET:COPILOT_API_KEY>"
- DATABASE_URL = "sqlite+aiosqlite:///./sisa.db"

Branch: sisa-scaffold
