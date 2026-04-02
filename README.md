# Python Assignment — Part 3: File I/O, APIs & Exception Handling

## Theme: Product Explorer & Error-Resilient Logger

A program that reads/writes files, calls the DummyJSON Products API, handles all failure scenarios, and keeps a timestamped error log.

## Tasks
- **Task 1** — Write notes to `python_notes.txt`, append extra lines, read back numbered, keyword search
- **Task 2** — Fetch 20 products, filter/sort by rating, fetch laptops category, simulate POST request
- **Task 3** — `safe_divide()`, `read_file_safe()` with `finally`, input validation loop for product lookup
- **Task 4** — Error logger using `datetime`, triggered with a bad URL (ConnectionError) and product 999 (404)

## Generated files
- `python_notes.txt` — created by running the script
- `error_log.txt` — created by running the script (errors accumulate across runs)

## How to run
```
python part3_api_files.py
```
Requires `requests` library: `pip install requests`

## Repository
https://github.com/Penwingz/python-assignment-part3
