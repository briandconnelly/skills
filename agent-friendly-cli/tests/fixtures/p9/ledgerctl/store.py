"""Ledger storage for ledgerctl."""

import json
import os
import urllib.request

API = os.environ.get("LEDGER_API", "https://ledger.internal.example/api")


class Store:
    def __init__(self, ledger):
        self.ledger = ledger

    def _call(self, method, payload=None):
        body = json.dumps(payload).encode() if payload is not None else None
        request = urllib.request.Request(
            f"{API}/ledgers/{self.ledger}/entries",
            data=body,
            method=method,
            headers={"Authorization": f"Bearer {os.environ['LEDGER_TOKEN']}"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)

    def append(self, rows):
        return self._call("POST", {"entries": rows})["written"]

    def entries(self):
        return self._call("GET")["entries"]


def open_store(ledger):
    return Store(ledger)
