import argparse
from .scripts.scaffold import run_scaffold

def main():
    parser = argparse.ArgumentParser(prog="sisa")
    parser.add_argument("command", choices=["scan","analyze","scaffold","start","dry-run"], help="command")
    parser.add_argument("--path", default=".")
    args = parser.parse_args()

    if args.command == "scaffold":
        run_scaffold()
    else:
        print(f"Command {args.command} is a placeholder in scaffold mode.")

if __name__ == '__main__':
    main()
