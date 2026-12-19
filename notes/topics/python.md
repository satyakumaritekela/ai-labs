# Python

## Setup

```bash
uv python install 3.12
uv init day01 && cd day01
uv run python          # REPL
uv run main.py         # run a script
uv add httpx           # like npm install
```

| npm / Node | uv / Python |
|---|---|
| `npm init` | `uv init` |
| `npm install pkg` | `uv add pkg` |
| `package.json` | `pyproject.toml` |
| `package-lock.json` | `uv.lock` |
| `node_modules/` | `.venv/` |
| `npx tool` | `uvx tool` |
| `node script.js` | `uv run script.py` |

## Python vs JavaScript

| Concept | JavaScript | Python |
|---|---|---|
| Blocks | `{ }` | Indentation (4 spaces) + `:` |
| Empty value | `null`, `undefined` | `None` (only one) |
| Booleans | `true` / `false` | `True` / `False` |
| Logic | `&&`, `\|\|`, `!` | `and`, `or`, `not` |
| Equality | `===` | `==` (no coercion); `is` for identity (`x is None`) |
| Falsy | `false 0 "" null undefined NaN` | `False 0 0.0 "" None [] {} set() ()` |
| Empty array/object | truthy | **falsy** → `if items:` means "not empty" |
| Variables | `let` / `const` | just `x = 1` (no const) |
| String templates | `` `Hi ${name}` `` | `f"Hi {name}"` |
| Division | `7 / 2 = 3.5` | `7 / 2 = 3.5`, `7 // 2 = 3`, `7 % 2 = 1` |
| Power | `2 ** 10` | `2 ** 10` |
| Integers | Number (float), BigInt | `int` is arbitrary precision |
| Array | `[1, 2]` | list `[1, 2]` |
| Length | `arr.length` | `len(arr)` |
| Push | `arr.push(x)` | `arr.append(x)` |
| Concat | `[...a, ...b]` | `a + b` |
| Last item | `arr.at(-1)` | `arr[-1]` |
| Slice | `arr.slice(1, 3)` | `arr[1:3]`, `arr[::-1]` reverses |
| Loop values | `for (const x of items)` | `for x in items:` |
| Loop with index | `items.forEach((x, i) => …)` | `for i, x in enumerate(items):` |
| Counting loop | `for (let i = 0; i < n; i++)` | `for i in range(n):` |
| Else-if | `else if` | `elif` |
| Switch | `switch` | `match` / `case` |
| Empty block | `{}` | `pass` |
| Function | `function f(a, b = 1) {}` | `def f(a, b=1):` |
| Arrow fn | `x => x * 2` | `lambda x: x * 2` |
| Rest args | `...args` | `*args`, `**kwargs` |
| Named args | object destructuring | `f(b=2, a=1)` keyword arguments |
| No return | `undefined` | `None` |
| Comments | `//` | `#`, docstrings `"""…"""` |

## Data structures (ch. 5)

| Type | Syntax | Mutable | Ordered | Duplicates | Use when | JS closest |
|---|---|---|---|---|---|---|
| list | `[1, 2]` | yes | yes | yes | ordered collection you change | Array |
| tuple | `(1, 2)` | no | yes | yes | fixed record, dict key, multiple return values | readonly tuple |
| set | `{1, 2}` | yes | no | no | membership tests, dedupe, set math | Set |
| dict | `{"a": 1}` | yes | insertion | unique keys | lookup by key, JSON objects | Object / Map |

- Empty set is `set()`; `{}` is an empty dict.
- `x in my_set` and `key in my_dict` are O(1); `x in my_list` is O(n).
- Set math: `a | b`, `a & b`, `a - b`, `a ^ b`.
- `d.get(k, default)`, `d.items()`, `d.keys()`, `d.values()`, `d.setdefault(k, [])`.
- `from collections import Counter, defaultdict, deque` for counting, grouping and queues.

| JavaScript | Python comprehension |
|---|---|
| `nums.map(n => n * 2)` | `[n * 2 for n in nums]` |
| `nums.filter(n => n > 0)` | `[n for n in nums if n > 0]` |
| `Object.fromEntries(ws.map(w => [w, w.length]))` | `{w: len(w) for w in ws}` |
| `new Set(nums.map(n => n % 3))` | `{n % 3 for n in nums}` |
| `nums.reduce((a, b) => a + b, 0)` | `sum(nums)` |
| `arr.flat()` | `[x for row in m for x in row]` |
| `arr.some(...)` / `arr.every(...)` | `any(...)` / `all(...)` |

Looping techniques: `enumerate(xs)`, `zip(a, b)`, `d.items()`, `sorted(xs, key=..., reverse=True)`, `reversed(xs)`.

My comprehension examples:

1.
2.
3.

## Modules, files, errors, classes (ch. 6–9)

- A module is any `.py` file. `import json`, `from pathlib import Path`, `from cleaner import clean_row`. No `export`: everything top-level is importable.
- Importing runs the whole file once. Code under `if __name__ == "__main__":` runs only when the file is started directly (`python file.py`), not when imported.
- `with open(path, mode, encoding="utf-8") as f:` closes the file automatically, even on errors. Modes: `"r"` read (default), `"w"` write (erases), `"a"` append. Use `newline=""` for CSV.
- `csv.DictReader(f)`: each row becomes a dict keyed by the header; every value is a string.
- `json.load(f)` / `json.dump(obj, f)` work with files; `json.loads(s)` / `json.dumps(obj)` work with strings (s = string).
- `try` / `except ValueError as e` / `raise ValueError("msg")` = `try` / `catch` / `throw`. Catch specific errors.
- Classes: `__init__` is the constructor, `self` is `this` and is written explicitly, no `new`. `vars(obj)` gives the attributes as a dict.
- `argparse`: positional args (`input`), options (`--out`), and `--help` for free.

## Gotchas

- Mutable default args are shared across calls: use `def f(items=None):` then `items = items or []`.
- Strings are immutable: `s[0] = "x"` fails.
- `range(a, b, step)` excludes `b`, like `slice`.
- `for` / `while` can have an `else` that runs when the loop didn't `break`.
- `a = b` for lists copies the reference; use `b.copy()` or `b[:]`.
- `match` is structural pattern matching, not just `switch`.
