# GenAI Learning — Claims Assistant

A hands-on learning project for the foundations needed to build and ship Generative AI applications. This README is the **cumulative revision guide** for Module 0. It records the concepts studied, practical examples, commands, common mistakes, GenAI connections, and practice-file locations.

> **Current progress:** Modules 0.1, 0.2 and 0.3 have been studied and practised. Module 0.4 (SQL) is next. The notes below are a revision guide; the individual practice files remain the executable source for each exercise.

---

## Project setup and folder structure

Project root (Windows):

```text
D:\GenAI-Learning\claims-assistant\
```

Current structure:

```text
claims-assistant/
├── .venv/                  # Isolated project environment (do not commit)
├── .env                    # Local secrets/API keys (do not commit)
├── .gitignore              # Files Git should ignore
├── main.py
├── pyproject.toml           # Project metadata and dependency declarations
├── uv.lock                  # Exact resolved dependency versions
├── README.md                # This cumulative revision guide
├── python_basics/           # Python practice scripts
├── data_practice/           # JSON, JSONL, CSV, pandas, regex and encoding
├── sql_practice/            # SQL exercises (upcoming)
├── api_practice/            # API exercises (upcoming)
└── git_docker/              # Git and Docker exercises (upcoming)
```

Run commands from the project root in the VS Code PowerShell terminal. Use `uv run` so the command runs inside the project's managed environment:

```powershell
uv run python_basics/01_variables_datatypes.py
```

Do not create project files inside `.venv`. Keep them in the relevant practice folder beside `.venv`.

---

# Module 0.1 — Environment Setup

## 1. Purpose

Set up a repeatable Python development environment. A project environment keeps its packages separate from other Python projects and makes it easier for another developer to reproduce the setup.

## 2. Tools

- **Python 3.11+:** Programming language/runtime used for the exercises.
- **VS Code:** Editor for writing and running code.
- **VS Code Python extension:** Python interpreter selection, run/debug support and editor assistance.
- **uv:** Python project and dependency manager. It can create environments, install dependencies, maintain a lock file and run scripts.
- **Git:** Version control; covered later in Module 0.6.

## 3. Important uv commands

Run these from the project root:

```powershell
uv init claims-assistant     # Create a project (used during initial setup)
uv add pydantic              # Add a runtime dependency
uv remove pydantic           # Remove a dependency
uv sync                      # Synchronise environment with project files
uv run main.py               # Run using the project environment
uv run python_basics/01_variables_datatypes.py
uv tree                      # Show dependency tree
uv lock                      # Update/refresh the lock file when needed
```

The project was already created, so do not run `uv init claims-assistant` again inside the existing project.

## 4. Project and dependency files

- `pyproject.toml` declares project metadata and direct dependencies (packages the project intentionally depends on).
- `uv.lock` records the exact resolved dependency versions, including transitive dependencies, to make installs reproducible.
- `.venv/` contains the local virtual environment and installed packages. Do not commit it.
- `.env` stores local environment variables such as API keys. Do not commit it.
- `.gitignore` tells Git which files and folders to leave out. Ensure it includes at least:

```gitignore
.venv/
.env
__pycache__/
*.pyc
```

Commit `pyproject.toml` and `uv.lock`; do not commit `.env` or `.venv`.

## 5. Environment variables and API keys

Keep API keys outside source code. A common approach is to store them in `.env` and load them with `python-dotenv`:

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ["GROQ_API_KEY"]
```

Never print, paste into Git, or log an API key. If a key is exposed, revoke/rotate it with the provider.

## 6. Verify the environment

```powershell
uv tree
Get-Content pyproject.toml
Get-Content uv.lock -TotalCount 25
uv sync
```

---

# Module 0.2 — Python Fundamentals for AI Engineers

## 1. Variables and data types

A **variable** is a name that refers to a value. Python determines the type at runtime.

```python
claim_id = "CLM101"       # str: text
amount = 5000              # int: whole number
premium = 1250.50          # float: decimal number
approved = True             # bool: True or False

print(type(claim_id))
print(type(amount))
```

Common conversions:

```python
amount_text = str(amount)
amount_number = int("5000")
premium_number = float("1250.50")
```

Use a conversion only when the input can validly be converted. Invalid conversions can raise `ValueError`.

**Practice:** `python_basics/01_variables_datatypes.py`

Run:

```powershell
uv run python_basics/01_variables_datatypes.py
```

## 2. Core collections

| Collection | Ordered? | Mutable? | Duplicates? | Typical use |
|---|---|---|---|---|
| `list` | Yes | Yes | Yes | A changeable sequence of claims |
| `tuple` | Yes | No | Yes | A fixed group of values |
| `set` | No guaranteed positional order | Yes | No | Unique values |
| `dict` | Insertion order | Yes | Keys unique | Key/value structured records |

```python
claim_ids = ["CLM101", "CLM102", "CLM101"]
unique_ids = set(claim_ids)
claim = {"claim_id": "CLM101", "amount": 5000}

print(claim_ids[0])
print(unique_ids)
print(claim["amount"])
```

Remember: dictionary access uses keys; list and tuple access uses numeric indexes. A set removes duplicates but should not be used when positional order matters.

**Practice:** `python_basics/02_collections.py`

Run: `uv run python_basics/02_collections.py`

## 3. Comprehensions

A comprehension creates a collection from an iterable, optionally applying a transformation or condition.

```python
amounts = [1000, 2500, 5000, 7500]
large_amounts = [amount for amount in amounts if amount >= 5000]
doubled = [amount * 2 for amount in amounts]
```

Equivalent basic loop:

```python
large_amounts = []
for amount in amounts:
    if amount >= 5000:
        large_amounts.append(amount)
```

Use comprehensions for simple transformations. Prefer a normal loop when the logic becomes difficult to read.

**Practice:** `python_basics/03_comprehensions.py`

Run: `uv run python_basics/03_comprehensions.py`

## 4. Functions, parameters and return values

A **function** is a reusable block of code. Parameters receive input; `return` sends a result back to the caller.

```python
def calculate_tax(amount: float, rate: float = 0.18) -> float:
    return amount * rate

print(calculate_tax(5000))
```

- A **default parameter** is used when the caller omits that argument.
- `*args` collects extra positional arguments into a tuple.
- `**kwargs` collects extra keyword arguments into a dictionary.
- `return` gives a value back; `print()` only displays it.

```python
def show_claim(claim_id, *tags, **details):
    print(claim_id)
    print(tags)
    print(details)
```

**Practice:** `python_basics/04_functions.py`

Run: `uv run python_basics/04_functions.py`

## 5. Type hints

Type hints document the expected types of variables, parameters and return values. Python does **not** automatically enforce ordinary type hints at runtime. Static analysis tools such as Pyright or mypy can check them.

```python
def get_claim_status(claim_id: str) -> str:
    return "approved"

amounts: list[int] = [1000, 2000]
optional_note: str | None = None
```

`-> None` means the function is not intended to return a useful value.

**Practice:** `python_basics/05_type_hints.py`

Run: `uv run python_basics/05_type_hints.py`

## 6. Decorators

A **decorator** wraps a function to add behaviour without changing the original function's main code. The `@decorator_name` syntax applies a decorator.

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Calling function")
        return func(*args, **kwargs)
    return wrapper

@log_call
def process_claim(claim_id):
    return f"Processed {claim_id}"
```

`*args` and `**kwargs` allow the wrapper to pass through different function arguments. `functools.wraps` preserves useful metadata from the original function.

GenAI/API use: logging, timing, retries and instrumentation can be implemented around functions with decorators, although production retry behaviour should be designed carefully.

**Practice:** `python_basics/06_decorators.py`

Run: `uv run python_basics/06_decorators.py`

## 7. Classes and objects

A **class** defines a type/blueprint. An **object** is an instance of that class. `__init__` initialises an object; `self` refers to the current instance.

```python
class Claim:
    def __init__(self, claim_id: str, amount: float):
        self.claim_id = claim_id
        self.amount = amount

    def show(self):
        print(self.claim_id, self.amount)

claim = Claim("CLM101", 5000)
claim.show()
```

- Attributes store object data.
- Methods are functions defined inside a class.
- `self.name` is an instance attribute.
- A double-underscore attribute such as `self.__name` triggers name mangling; it is not absolute security or true private access control.

Method overriding occurs when a subclass provides its own implementation of an inherited method. In ordinary Python, overriding therefore involves inheritance.

**Practice:** `python_basics/07_classes.py`

Run: `uv run python_basics/07_classes.py`

## 8. Dataclasses

`@dataclass` reduces boilerplate for classes mainly used to hold data. It can generate methods such as `__init__` and a useful representation.

```python
from dataclasses import dataclass

@dataclass
class Document:
    document_id: str
    title: str
    page_count: int
    processed: bool

doc = Document("DOC101", "Insurance Policy", 25, True)
print(doc)
```

A dataclass is useful for trusted in-process data structures. For validating untrusted external input or LLM-produced structured data, Pydantic is often a better fit.

**Practice:** `python_basics/08_dataclasses.py`

Run: `uv run python_basics/08_dataclasses.py`

## 9. Exception handling

Exceptions represent errors or unusual conditions during execution. Handle errors you can reasonably recover from; do not silently hide unexpected failures.

```python
try:
    amount = float("5000")
except ValueError:
    print("Amount must be numeric")
else:
    print("Valid amount:", amount)
finally:
    print("Validation attempt finished")
```

- `try`: code that may fail.
- `except`: handles a matching exception.
- `else`: runs if no exception occurred in `try`.
- `finally`: runs whether or not an exception occurred.
- `raise`: raises an exception explicitly.
- Custom exceptions can represent domain-specific errors.

Catch specific exception types where possible rather than using a broad `except:`.

**Practice:** `python_basics/09_exception_handling.py`

Run: `uv run python_basics/09_exception_handling.py`

## 10. Logging

Use Python's `logging` module for application diagnostics. Unlike temporary `print()` calls, logs support severity levels and configurable output.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logging.debug("Detailed diagnostic information")
logging.info("Claim processing started")
logging.warning("Claim is missing optional data")
logging.error("Claim processing failed")

try:
    result = 10 / 0
except ZeroDivisionError:
    logging.exception("Calculation failed")
```

Levels from least to most severe: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`. `logging.exception()` includes traceback information when called inside an exception handler.

GenAI use: record request IDs, model names, latency, token counts and failures. Never log API keys, passwords or unnecessary personal/sensitive data.

**Practice:** `python_basics/10_logging.py`

Run: `uv run python_basics/10_logging.py`

## 11. Virtual environments and dependency management

A **virtual environment** isolates the packages used by one project from packages used by other projects. This avoids dependency conflicts between projects.

Important uv commands:

| Command | Purpose |
|---|---|
| `uv add package` | Add a dependency |
| `uv remove package` | Remove a dependency |
| `uv sync` | Install/synchronise dependencies from project files |
| `uv run script.py` | Run using the project environment |
| `uv tree` | Show dependency tree |
| `uv lock` | Resolve/update lock file |

`pyproject.toml` declares dependencies; `uv.lock` pins the resolved dependency graph. Keep both under version control. Do not commit `.venv` or `.env`.

Optional manual activation in PowerShell:

```powershell
.venv\Scripts\Activate.ps1
deactivate
```

Using `uv run` from the project root is sufficient for the current workflow; manual activation is not required for each script.

## 12. Asynchronous Python

**Synchronous** code generally waits for each operation to finish before moving to the next. **Asynchronous** code can pause at an awaitable operation and let other tasks make progress while waiting.

This is especially useful for I/O-bound work such as HTTP requests to LLM APIs, where much of the time is spent waiting for a network response.

```python
import asyncio

async def call_model(name: str):
    print("Starting", name)
    await asyncio.sleep(2)  # stand-in for network I/O
    print("Finished", name)

async def main():
    await asyncio.gather(
        call_model("request-1"),
        call_model("request-2"),
        call_model("request-3"),
    )

asyncio.run(main())
```

- `async def` defines a coroutine function.
- `await` waits for an awaitable without blocking the event loop in the same way as a synchronous wait.
- `asyncio.run()` starts the event loop for a top-level async program.
- `asyncio.gather()` runs multiple awaitables concurrently.
- A synchronous blocking HTTP call inside `async def` can block the event loop and defeat the benefit of async.
- Use an async HTTP client such as `httpx.AsyncClient` for async HTTP workflows.
- Use `asyncio.Semaphore` or another limit to control concurrency and avoid overwhelming a provider.

Concurrency is not the same as parallel CPU execution. Async is particularly effective for many I/O-bound operations.

**Practice:** `python_basics/11_async_python.py`

Run: `uv run python_basics/11_async_python.py`

## 13. Pydantic

Pydantic validates and parses data against Python model definitions. It is useful at application boundaries where data arrives from an API, a file or an LLM response.

```python
from pydantic import BaseModel, Field

class ClaimDecision(BaseModel):
    claim_id: str
    approved: bool
    amount_inr: float = Field(ge=0)
    reason: str

decision = ClaimDecision(
    claim_id="CLM101",
    approved=True,
    amount_inr=5000,
    reason="Valid insurance claim",
)

print(decision.amount_inr)
print(decision.model_dump())
```

Important concepts:

- `BaseModel`: base class for a Pydantic model.
- Field annotations such as `str`, `bool` and `float` define expected field types.
- `Field(ge=0)` sets a lower bound of zero or more.
- `ValidationError` is raised when data cannot be validated.
- Default/lax validation may coerce some compatible inputs, depending on type and Pydantic version.
- Strict mode (`ConfigDict(strict=True)`) reduces or disables coercion for stricter input checking.
- `model_dump()` converts a model to a Python dictionary.
- `model_validate()` validates input data against a model.

Example strict model configuration:

```python
from pydantic import BaseModel, ConfigDict

class StrictClaim(BaseModel):
    model_config = ConfigDict(strict=True)
    claim_id: str
    approved: bool
```

An LLM response is not automatically trustworthy just because it looks like JSON. Parse and validate it, handle validation errors, and apply business rules separately.

**Practice:** `python_basics/12_pydantic_basics.py`

Run: `uv run python_basics/12_pydantic_basics.py`

---

# Module 0.3 — Working with Data

## 1. JSON

**JSON (JavaScript Object Notation)** is a text format for exchanging structured data. It supports objects, arrays, strings, numbers, booleans and null.

```json
{
  "claim_id": "CLM101",
  "approved": true,
  "amount": 5000,
  "reason": "Valid insurance claim"
}
```

Python's `json` module provides four commonly used functions:

| Function | Converts | Works with |
|---|---|---|
| `json.dumps(data)` | Python object → JSON string | String in memory |
| `json.loads(text)` | JSON string → Python object | String in memory |
| `json.dump(data, file)` | Python object → JSON text in file | File object |
| `json.load(file)` | JSON text in file → Python object | File object |

Example:

```python
import json

claim = {"claim_id": "CLM101", "amount": 5000}
json_text = json.dumps(claim)
restored = json.loads(json_text)

with open("claim.json", "w", encoding="utf-8") as file:
    json.dump(claim, file, indent=4)

with open("claim.json", "r", encoding="utf-8") as file:
    loaded_claim = json.load(file)
```

`indent=4` makes the written JSON easier for a person to read. JSON's `true`, `false` and `null` correspond to Python's `True`, `False` and `None` after parsing.

**Practice:**
- `data_practice/01_json_basics.py`
- `data_practice/02_json_file_operations.py`

## 2. JSONL (JSON Lines)

JSONL stores one independent JSON value—commonly one object—per line. It is convenient for streaming, appending and processing records one at a time.

```jsonl
{"claim_id": "CLM101", "amount": 5000}
{"claim_id": "CLM102", "amount": 7500}
{"claim_id": "CLM103", "amount": 3000}
```

Read each line and parse it separately:

```python
import json

with open("data_practice/03_claims.jsonl", "r", encoding="utf-8") as file:
    for line in file:
        if not line.strip():
            continue
        claim = json.loads(line)
        print(claim["claim_id"])
```

- `json.loads(line)` parses one JSON string into a Python object.
- `if not line.strip(): continue` skips blank or whitespace-only lines.
- A blank line is not a valid JSON object; attempting to parse it can raise `JSONDecodeError`.

GenAI use: prompt/response logs, evaluation examples, training records and large datasets processed record by record.

**Practice:** `data_practice/03_claims.jsonl` (input data) and `data_practice/04_jsonl_basics.py` (reader script).

## 3. CSV

**CSV (Comma-Separated Values)** is a simple tabular text format. The first row often contains column headers.

```csv
claim_id,amount,approved
CLM101,5000,True
CLM102,7500,False
CLM103,3000,True
```

Read rows as dictionaries using the standard library:

```python
import csv

with open("data_practice/05_claims.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        amount = int(row["amount"])
        approved = row["approved"].lower() == "true"
        print(row["claim_id"], amount, approved)
```

- `csv.DictReader(file)` uses header names as dictionary keys.
- `csv.reader(file)` returns rows as lists.
- CSV fields are read as strings; convert values to `int`, `float` or `bool` when needed.
- `newline=""` is the recommended way to open CSV files with Python's `csv` module.

**Practice:** `data_practice/05_claims.csv` (input data) and `data_practice/06_csv_basics.py` (reader script).

## 4. Pandas

Pandas is a Python library for loading, cleaning, transforming and analysing structured/tabular data.

Install it in this project:

```powershell
uv add pandas
```

A **DataFrame** is a two-dimensional table with rows and columns. A **Series** is a one-dimensional labelled array, commonly a DataFrame column.

```python
import pandas as pd

df = pd.read_csv("data_practice/05_claims.csv")

print(df.head())                         # First five rows
print(df.head(2))                        # First two rows
print(df.columns)                        # Column labels
print(df.shape)                          # (row_count, column_count)
print(df.info())                         # Column types and non-null counts
print(df.describe())                     # Summary statistics for numeric columns
print(df[df["amount"] > 4000])           # Filter rows
print(df.groupby("approved")["amount"].sum())  # Group and aggregate
print(df.sort_values("amount", ascending=False))
print(df[["claim_id", "amount"]])       # Select columns
```

Core operations:

- **Load:** `pd.read_csv()` reads a CSV file into a DataFrame.
- **Inspect:** `head()`, `columns`, `shape`, `info()` and `describe()` help understand data.
- **Filter:** `df[df["amount"] > 4000]` selects rows meeting a condition.
- **Group/aggregate:** `groupby()` groups rows; `sum()`, `mean()`, `count()` and similar functions aggregate values.
- **Sort:** `sort_values()` orders rows.
- **Select columns:** `df[["claim_id", "amount"]]` selects chosen columns.

GenAI use: preparing datasets, analysing token usage, reviewing model evaluation results and summarising RAG metrics.

**Practice:**
- `data_practice/07_pandas_basics.py`
- `data_practice/08_pandas_operations.py`

## 5. Regular expressions (Regex)

Regex is a pattern language for finding, extracting, splitting or replacing text. Python provides it through the `re` module.

```python
import re

text = "Claim ID: CLM101; Policy ID: POL2025; Email: amit@example.com"

claim_ids = re.findall(r"CLM\d+", text)
policy_ids = re.findall(r"POL\d+", text)
emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
redacted = re.sub(r"CLM\d+", "CLAIM_REDACTED", text)
```

Common regex symbols:

| Pattern | Meaning |
|---|---|
| `\d` | A digit (0–9) |
| `\d+` | One or more digits |
| `\w` | A word character (letters, digits or underscore in the usual Unicode-aware mode) |
| `\w+` | One or more word characters |
| `+` | One or more repetitions |
| `*` | Zero or more repetitions |
| `.` | Any character except newline by default |
| `^` | Start of string/line (depending on flags) |
| `$` | End of string/line (depending on flags) |

Useful functions:

- `re.findall()` returns all non-overlapping matches.
- `re.search()` finds the first match anywhere in the string.
- `re.match()` checks for a match at the start of the string.
- `re.sub()` replaces matching text.
- `re.split()` splits text using a pattern.

The leading `r` in `r"CLM\d+"` makes a raw Python string, which is convenient for regex backslashes. Regex is useful for simple pattern extraction and redaction, but it is not a substitute for robust validation of complex structured data. Use Pydantic for structured models and validation.

GenAI use: extracting identifiers, cleaning text and redacting patterns before processing. Avoid relying on a simple regex as the only control for sensitive-data protection.

**Practice:** `data_practice/09_regex_basics.py`

## 6. Text encoding

Computers store bytes. **Encoding** converts text into bytes; **decoding** converts bytes back into text. UTF-8 is a widely used encoding that supports English, Hindi and many other writing systems.

```python
text = "Claim approved – भुगतान सफल ₹5000"

with open("data_practice/claim_text.txt", "w", encoding="utf-8") as file:
    file.write(text)

with open("data_practice/claim_text.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

- Specify `encoding="utf-8"` when reading/writing text files so the encoding is explicit and consistent.
- An incorrect encoding assumption can cause `UnicodeDecodeError` or mojibake (garbled text).
- `errors="replace"` can replace undecodable bytes, but this loses the original characters; use it only when that trade-off is acceptable.

GenAI use: ingesting multilingual documents, policy text, user prompts and extracted document content without corrupting characters.

**Practice:** `data_practice/10_encoding_basics.py`; generated data file: `data_practice/claim_text.txt`.

---

# Practice file index

Run these commands from `D:\GenAI-Learning\claims-assistant` in PowerShell. Data files such as `.json`, `.jsonl`, `.csv` and `.txt` are inputs; run the `.py` scripts, not the data files.

## Python basics

```powershell
uv run python_basics/01_variables_datatypes.py
uv run python_basics/02_collections.py
uv run python_basics/03_comprehensions.py
uv run python_basics/04_functions.py
uv run python_basics/05_type_hints.py
uv run python_basics/06_decorators.py
uv run python_basics/07_classes.py
uv run python_basics/08_dataclasses.py
uv run python_basics/09_exception_handling.py
uv run python_basics/10_logging.py
uv run python_basics/11_async_python.py
uv run python_basics/12_pydantic_basics.py
```

## Data practice

```powershell
uv run data_practice/01_json_basics.py
uv run data_practice/02_json_file_operations.py
uv run data_practice/04_jsonl_basics.py
uv run data_practice/06_csv_basics.py
uv run data_practice/07_pandas_basics.py
uv run data_practice/08_pandas_operations.py
uv run data_practice/09_regex_basics.py
uv run data_practice/10_encoding_basics.py
```

---

# Interview revision — Modules 0.1 to 0.3

**Q: Why use a virtual environment?**  
To isolate a project's dependencies and avoid conflicts with other projects.

**Q: What is the difference between `pyproject.toml` and `uv.lock`?**  
`pyproject.toml` declares the project's dependencies and metadata. `uv.lock` records the exact resolved dependency versions for reproducible installs.

**Q: What is the difference between a list and a tuple?**  
Both are ordered and allow duplicates, but a list is mutable while a tuple is immutable.

**Q: What are `*args` and `**kwargs`?**  
`*args` collects extra positional arguments into a tuple; `**kwargs` collects extra keyword arguments into a dictionary.

**Q: Are Python type hints enforced at runtime?**  
Not by Python itself. They document expected types and can be checked by static type-checking tools.

**Q: What is a decorator?**  
A callable that wraps another callable to add or change behaviour without rewriting the wrapped function's core logic.

**Q: What is the difference between a class and an object?**  
A class defines the structure/behaviour; an object is an instance of that class.

**Q: Why use logging instead of print?**  
Logging provides severity levels, timestamps, configurable destinations and traceback support, which are useful for diagnosing applications.

**Q: Why is async useful for LLM API calls?**  
LLM calls are often I/O-bound and spend time waiting for network responses. Async lets other tasks progress while one request is waiting, subject to concurrency limits.

**Q: Why should we not call a synchronous HTTP client inside an async workflow?**  
A blocking call can block the event loop and prevent other coroutines from progressing. Use an async client for async requests.

**Q: Why use Pydantic with LLM output?**  
LLM output can be malformed or have incorrect types. Pydantic parses and validates data against a defined schema, allowing the application to handle validation failures.

**Q: What is the difference between JSON and JSONL?**  
JSON commonly represents a complete structured document. JSONL stores independent JSON values, typically one object per line.

**Q: What is the difference between `dump()` and `dumps()`?**  
`dump()` writes JSON to a file object; `dumps()` returns JSON text as a string. Likewise, `load()` reads from a file and `loads()` parses a string.

**Q: Why use JSONL for GenAI logs or evaluation data?**  
Each record can be appended and processed independently, which is convenient for large collections of prompts, responses and evaluation examples.

**Q: What is a pandas DataFrame?**  
A two-dimensional labelled data structure organised into rows and columns.

**Q: What does `groupby()` do?**  
It divides rows into groups based on one or more keys so an aggregation such as sum, mean or count can be calculated for each group.

**Q: What is Regex used for?**  
Finding, extracting, splitting or replacing text that matches a pattern.

**Q: Why specify UTF-8 when opening a text file?**  
It makes the expected text encoding explicit and helps preserve multilingual characters consistently.

---

# What's next — Module 0.4 SQL

The next learning section will cover:

1. `SELECT`, `WHERE`, `ORDER BY` and `LIMIT`.
2. Aggregate functions: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`.
3. `GROUP BY` and `HAVING`.
4. Joins: `INNER JOIN`, `LEFT JOIN` and related concepts.
5. Window functions.
6. Table design, primary keys, foreign keys and data types.
7. Indexes and query performance; reading `EXPLAIN` / `EXPLAIN ANALYZE`.
8. Transactions and ACID basics.
9. A claims-oriented SQL practice dataset and exercises.

The goal is practical SQL for application data, analytics and GenAI observability—not database administration mastery.
