# Runbook (scaffold)

1. Install dependencies: poetry install
2. Initialize DB: python bootstrap_sitr.py
3. Create Secrets in GitHub Settings or Key Vault.
4. Run scaffold: poetry run python -m src.sisa.cli scaffold
5. To start analysis manually after review: set run.lock = true and run appropriate command (documented per module).
