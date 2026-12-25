# Instructions

- Run the tests from the repo root before every commit: `python3 -m unittest discover -s tests -t .`
- Accepted ADRs under `docs/adr/` are binding until an ADR marked as superseding them is accepted.
  Start from [docs/adr/0001-count-in-memory.md](docs/adr/0001-count-in-memory.md).
- The system map is [docs/architecture.md](docs/architecture.md).
- A pull request that changes behavior updates the doc that describes it; CI fails when `src/` changes and no doc does.
