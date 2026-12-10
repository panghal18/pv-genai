# Python Functions (`def`) & Error Handling — Quick Reference

Functions turn one-off scripts into reusable, testable building blocks for `pv-genai` and `pytest`.

---

## 1. Anatomy of a Clean Function

```python
def parse_age(raw_age: str | int | float | None) -> int | None:
    """Safely convert raw patient age to an integer, or return None."""
    if raw_age is None or isinstance(raw_age, bool):
        return None
    try:
        return int(raw_age)
    except (ValueError, TypeError):
        return None
```

* **`def name(param: type = default) -> return_type:`** — Type hints tell other engineers what goes in and what comes out.
* **`"""Docstring"""`** — One-line summary of what the function does.
* **Single Responsibility:** One function = one job (e.g., `parse_age` only parses age, so you can reuse it for pediatric `< 18`, elderly `>= 65`, or average age).

---

## 2. `print()` vs `return`

* **`print(x)`** only displays text on screen and gives **`None`** back to Python.
* **`return x`** sends actual data (`int`, `bool`, `list`, `dict`) back to the caller or `pytest`.
* **Rule:** Helper functions always **`return`** data; leave `print()` for the bottom of the script.

---

## 3. Error Handling (`try / except`)

```python
try:
    age = int(raw_age)
except (ValueError, TypeError):
    age = None
```

* Always catch **specific errors** (`ValueError`, `TypeError`, `requests.RequestException`).
* **Never** use a bare `except:` — it silently hides real typos (`NameError`) and bugs.

---

## 4. Week 2 Traps to Remember

| Trap | Wrong | Right |
| :--- | :--- | :--- |
| **Neonate age `0` treated as missing** | `if age and age >= 65:` | `if age is not None and age >= 65:` |
| **String `"False"` is truthy!** | `"elderly": "False"` | `"elderly": False` |
| **Boolean sneaks into `int()` (`int(True) == 1`)** | `int(value) == 1` | `if isinstance(value, bool): return False` |
| **Verbose boolean return** | `if x >= 65: return True else: return False` | `return x >= 65` |
| **Testing/importing side effects** | Loose `print(...)` at bottom of file | Put runner code inside `if __name__ == "__main__":` |

---

## 5. `if __name__ == "__main__":`

```python
if __name__ == "__main__":
    summary = analyze_safety_batch(batch_reports)
    print(summary)
```

* When you **run the file directly** (`python file.py`), `__name__` is `"__main__"` → this block runs.
* When **`pytest` or another module imports your functions**, `__name__` is the filename → this block does **not** run, so imports stay clean.