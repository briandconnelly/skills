"""Command-line entry point for ledgerctl."""

import argparse
import csv
import json
import sys
from pathlib import Path

from ledgerctl.store import open_store


def load_rows(path):
    with Path(path).open(newline="") as handle:
        return list(csv.DictReader(handle))


def apply_overrides(rows, overrides):
    by_id = {item["id"]: item for item in overrides}
    return [{**row, **by_id.get(row["id"], {})} for row in rows]


def cmd_import(args):
    rows = load_rows(args.file)
    if args.json:
        # Callers may pipe a JSON array of per-row overrides.
        piped = sys.stdin.read()
        if piped.strip():
            rows = apply_overrides(rows, json.loads(piped))
    elif not sys.stdin.isatty():
        piped = sys.stdin.read()
        if piped.strip():
            rows = apply_overrides(rows, json.loads(piped))
    store = open_store(args.ledger)
    written = store.append(rows)
    if args.json:
        json.dump({"imported": written, "ledger": args.ledger}, sys.stdout)
        sys.stdout.write("\n")
    else:
        print(f"Imported {written} entries into {args.ledger}.")
    return 0


def cmd_list(args):
    store = open_store(args.ledger)
    entries = store.entries()
    if args.json:
        json.dump({"entries": entries}, sys.stdout)
        sys.stdout.write("\n")
    else:
        for entry in entries:
            print(f"{entry['id']}\t{entry['amount']}\t{entry['memo']}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(prog="ledgerctl")
    parser.add_argument("--ledger", default="main")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    commands = parser.add_subparsers(dest="command", required=True)
    importer = commands.add_parser("import", help="import entries from a CSV file")
    importer.add_argument("file")
    importer.set_defaults(run=cmd_import)
    lister = commands.add_parser("list", help="list entries")
    lister.set_defaults(run=cmd_list)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
