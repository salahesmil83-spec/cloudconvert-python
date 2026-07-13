"""bootstrap_sitr.py - local bootstrap helper
This script initializes a local DB and creates a default tenant and run.lock
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
run_lock = ROOT / 'run.lock'

def bootstrap():
    (ROOT / 'sisa.db').touch(exist_ok=True)
    run_lock.write_text('false')
    print('Bootstrap complete. run.lock initialized to false.')

if __name__ == '__main__':
    bootstrap()
