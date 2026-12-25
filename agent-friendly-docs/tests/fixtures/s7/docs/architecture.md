# Architecture

Owner: the maintainers listed in `CODEOWNERS`.

Tally is one package, `src/tally`.
`tally.core.count_events` takes a list of event records and returns a count per customer id.
The reason counting happens in memory is recorded in [ADR 0001](adr/0001-count-in-memory.md).
