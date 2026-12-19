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

## Gotchas

- Mutable default args are shared across calls: use `def f(items=None):` then `items = items or []`.
- Strings are immutable: `s[0] = "x"` fails.
- `range(a, b, step)` excludes `b`, like `slice`.
- `for` / `while` can have an `else` that runs when the loop didn't `break`.
- `a = b` for lists copies the reference; use `b.copy()` or `b[:]`.
- `match` is structural pattern matching, not just `switch`.
