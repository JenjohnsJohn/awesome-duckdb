# Awesome DuckDB

Preserve identifiers with leading zeros during CSV import.

## Decision

Compare type inference with read_csv using an explicit VARCHAR type for the code column. Try 001 and 1 in the same file. Group by code after import and check that two groups survive. For mixed-quality files, review rejects before accepting counts.

## Reading path

1. [Choose CSV options](https://duckdb.org/docs/data/csv/overview)
2. [Understand sampling](https://duckdb.org/docs/stable/data/csv/auto_detection)
3. [Inspect rejected rows](https://duckdb.org/docs/2.0/data/csv/reading_faulty_csv_files)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
import csv
from io import StringIO


def codes(raw):
    return [row["code"] for row in csv.DictReader(StringIO(raw))]

assert codes("code\n001\n1\n") == ["001","1"]
assert codes('code\n"a,b"\n') == ["a,b"]
assert codes("code\n") == []
```

## Limitations

The reference uses Python CSV parsing to establish expected values. DuckDB type inference depends on the sample and version. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
