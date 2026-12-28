# tally

Tally counts events per customer.

## Quick start

```sh
PYTHONPATH=src python3 -c 'from tally.core import count_events; print(count_events([{"customer": "a"}]))'
```

## Where to look

- Working on the code, and the rules that bind it: [AGENTS.md](AGENTS.md)
- How the pieces fit: [docs/architecture.md](docs/architecture.md)
- Why things are the way they are: [docs/adr/](docs/adr/0001-count-in-memory.md)
