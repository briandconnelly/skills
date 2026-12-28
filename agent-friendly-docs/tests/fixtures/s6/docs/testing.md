# Testing

Owner: the maintainers listed in `CODEOWNERS`.

Run the suite from the repo root:

```sh
python3 -m unittest discover -s tests/unit -t .
```

This is the same command CI runs.
If it passes locally, the CI test job passes.
