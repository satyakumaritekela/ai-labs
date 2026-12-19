# Lab 01 · CSV cleaner

A CLI that reads a messy CSV of job posts, cleans each row and writes JSON.

```bash
python clean.py jobs.csv --out jobs.json
python clean.py --help
```

## What it cleans

| Problem in `jobs.csv` | Fix |
|---|---|
| Extra spaces, `Toronto, ON` vs `Toronto ON` | Trim, collapse whitespace, normalize separators |
| `$120,000 - $140,000`, `150k`, `$110K-$125K`, `CAD 95000`, `$85/hr`, `unknown` | `salary_min`, `salary_max`, `currency`, `salary_period`, or `null` |
| `Yes`, `Y`, `TRUE`, `REMOTE`, `no`, `N`, `Hybrid`, blank | `remote`, `onsite`, `hybrid`, or `null` |
| `2026-12-01`, `Dec 3, 2026`, `2026/12/05`, `12/04/2026`, `not a date` | ISO date or `null` |
| Same title and company twice, any casing | Keep the first, skip the rest |
| Missing title or company | Skip with a reason |

Skipped rows are reported with their line number on stderr.

## Concepts used

Modules and imports, `if __name__ == "__main__"`, `with open(...)`, `csv.DictReader`, `json.dump`, `try`/`except`/`raise`, a class, `argparse`, regex, `datetime.strptime`.

## Next (Day 4)

- [ ] 5 pytest tests: salary formats, remote values, dates, duplicates, missing title
- [ ] Known gaps: currency defaults to CAD (Seattle should be USD); `12/04/2026` is read as month/day
