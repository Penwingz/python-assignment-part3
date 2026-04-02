

import requests
from datetime import datetime


def log_error(var_FunctionName, var_ErrorType, var_ErrorMsg):
    var_Timestamp  = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    var_LogEntry   = f"[{var_Timestamp}] ERROR in {var_FunctionName}: {var_ErrorType} — {var_ErrorMsg}\n"
    with open("error_log.txt", "a", encoding="utf-8") as var_LogFile:
        var_LogFile.write(var_LogEntry)






var_NoteLines = [  # initial 5 topics written in one pass
    "Topic 1: Variables store data. Python is dynamically typed.\n",
    "Topic 2: Lists are ordered and mutable.\n",
    "Topic 3: Dictionaries store key-value pairs.\n",
    "Topic 4: Loops automate repetitive tasks.\n",
    "Topic 5: Exception handling prevents crashes.\n",
]
with open("python_notes.txt", "w", encoding="utf-8") as var_NotesFile:
    var_NotesFile.writelines(var_NoteLines)
print("\n  File written successfully.")
with open("python_notes.txt", "a", encoding="utf-8") as var_NotesFile:
    var_NotesFile.write("Topic 6: Functions help us reuse code and keep things organised.\n")
    var_NotesFile.write("Topic 7: Modules let us import and use code written by others.\n")
print("  Lines appended.")


with open("python_notes.txt", "r", encoding="utf-8") as var_NotesFile:
    var_AllLines = var_NotesFile.readlines()
var_LineCount = len(var_AllLines)
for var_LineNum, var_Line in enumerate(var_AllLines, start=1):
    print(f"{var_LineNum}. {var_Line.rstrip()}")
print(f"\n  Total lines in file: {var_LineCount}")
var_SearchKeyword = input("\n  Enter a keyword to search for in the notes: ").strip()
var_Matches = [line.rstrip() for line in var_AllLines if var_SearchKeyword.lower() in line.lower()]
if var_Matches:
    print(f"\n  Lines containing '{var_SearchKeyword}':")
    for var_Match in var_Matches:
        print(f"    {var_Match}")
else:
    print(f"\n  No lines found containing '{var_SearchKeyword}'. Try another keyword.")





var_BaseUrl = "https://dummyjson.com/products"

# --- Step 1: Fetch and display 20 products ---

var_Products20 = []   # we'll fill this if the request succeeds

try:
    var_Resp20 = requests.get(f"{var_BaseUrl}?limit=20", timeout=5)

    # Print a formatted table header — format exactly as specified
    print(f"{'ID':<4} | {'Title':<30} | {'Category':<13} | {'Price':<8} | {'Rating'}")
    print("-" * 72)

    var_Products20 = var_Resp20.json()["products"]
    for var_Prod in var_Products20:
        print(
            f"{var_Prod['id']:<4} | {var_Prod['title'][:30]:<30} | "
            f"{var_Prod['category'][:13]:<13} | ${var_Prod['price']:<7.2f} | {var_Prod['rating']}"
        )

except requests.exceptions.ConnectionError:
    print("  Connection failed. Please check your internet.")
    log_error("fetch_products", "ConnectionError", "Could not reach dummyjson.com")
except requests.exceptions.Timeout:
    print("  Request timed out. Try again later.")
    log_error("fetch_products", "Timeout", "Request exceeded 5 seconds")
except Exception as var_Err:
    print(f"  Unexpected error: {var_Err}")
    log_error("fetch_products", "Exception", str(var_Err))

# --- Step 2: Filter by rating >= 4.5, sort by price descending ---

if var_Products20:
    # Filter first
    var_HighRated = [p for p in var_Products20 if p["rating"] >= 4.5]

    # Sort in-place by price descending (highest price first)
    var_HighRated.sort(key=lambda p: p["price"], reverse=True)

    print(f"{'ID':<4} | {'Title':<30} | {'Price':<8} | {'Rating'}")
    print("-" * 56)
    for var_Prod in var_HighRated:
        print(
            f"{var_Prod['id']:<4} | {var_Prod['title'][:30]:<30} | "
            f"${var_Prod['price']:<7.2f} | {var_Prod['rating']}"
        )
else:
    print("  No products available to filter (fetch may have failed).")

# --- Step 3: Fetch laptops category ---

try:
    var_RespLaptops = requests.get(f"{var_BaseUrl}/category/laptops", timeout=5)
    var_Laptops     = var_RespLaptops.json().get("products", [])

    if var_Laptops:
        for var_Laptop in var_Laptops:
            print(f"  {var_Laptop['title']:<35} ${var_Laptop['price']:.2f}")
    else:
        print("  No laptops found.")

except requests.exceptions.ConnectionError:
    print("  Connection failed. Please check your internet.")
    log_error("fetch_laptops", "ConnectionError", "Could not reach dummyjson.com")
except requests.exceptions.Timeout:
    print("  Request timed out. Try again later.")
    log_error("fetch_laptops", "Timeout", "Laptops request exceeded 5 seconds")
except Exception as var_Err:
    print(f"  Unexpected error: {var_Err}")
    log_error("fetch_laptops", "Exception", str(var_Err))

# --- Step 4: POST — Add a custom product (simulated) ---

var_NewProduct = {
    "title":       "My Custom Product",
    "price":       999,
    "category":    "electronics",
    "description": "A product I created via API"
}

try:
    var_PostResp = requests.post(f"{var_BaseUrl}/add", json=var_NewProduct, timeout=5)
    print("  Server response:")
    print(f"  {var_PostResp.json()}")

except requests.exceptions.ConnectionError:
    print("  Connection failed. Please check your internet.")
    log_error("post_product", "ConnectionError", "Could not reach dummyjson.com")
except requests.exceptions.Timeout:
    print("  Request timed out. Try again later.")
    log_error("post_product", "Timeout", "POST request exceeded 5 seconds")
except Exception as var_Err:
    print(f"  Unexpected error: {var_Err}")
    log_error("post_product", "Exception", str(var_Err))


# =============================================================================
# TASK 3 — Exception Handling
# =============================================================================
# Part A: safe_divide function
# Part B: read_file_safe function with finally
# Part C: All API calls already wrapped (done in Task 2)
# Part D: Product ID lookup loop with input validation
# =============================================================================


# --- Part A: Guarded Calculator ---

def safe_divide(var_Num_A, var_Num_B):
    """
    Divide two numbers safely.
    Returns the result, or an error string if division fails.
    """
    try:
        return var_Num_A / var_Num_B
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print(f"  safe_divide(10, 2)      = {safe_divide(10, 2)}")
print(f"  safe_divide(10, 0)      = {safe_divide(10, 0)}")
print(f"  safe_divide('ten', 2)   = {safe_divide('ten', 2)}")

# --- Part B: Guarded File Reader ---

def read_file_safe(var_Filename):
    """
    Try to open and read a file, returning its full content.
    If the file doesn't exist, prints an error message.
    The finally block always prints, whether we succeeded or not.
    """
    var_Content = None
    try:
        with open(var_Filename, "r", encoding="utf-8") as var_File:
            var_Content = var_File.read()
        return var_Content
    except FileNotFoundError:
        print(f"  Error: File '{var_Filename}' not found.")
        return None
    finally:
        # This runs no matter what — even if an exception was raised
        print("  File operation attempt complete.")

print("  Testing with 'python_notes.txt' (should succeed):")
var_Result = read_file_safe("python_notes.txt")
if var_Result:
    print(f"  File has {len(var_Result.splitlines())} lines.")

print("\n  Testing with 'ghost_file.txt' (should fail gracefully):")
read_file_safe("ghost_file.txt")

# --- Part C: Note on API error handling ---
# All requests.get() and requests.post() calls in Task 2 are already
# wrapped in try-except blocks handling ConnectionError, Timeout, and
# general Exception. See Task 2 above.

# --- Part D: Product ID lookup loop with input validation ---

print("\n  Enter a product ID to look up (1-100). Type 'quit' to exit.")

var_LookupActive = True
while var_LookupActive:
    var_UserInput = input("  Enter a product ID to look up (1-100), or 'quit' to exit: ").strip()

    if var_UserInput.lower() == "quit":
        var_LookupActive = False
        print("  Exiting lookup.")
        break

    # Validate: must be an integer in range 1–100
    try:
        var_ProductId = int(var_UserInput)
        if not (1 <= var_ProductId <= 100):
            print(f"  ⚠ '{var_UserInput}' is out of range. Please enter a number between 1 and 100.")
            continue   # ask again
    except ValueError:
        print(f"  ⚠ '{var_UserInput}' is not a valid integer. Please try again.")
        continue

    # Valid ID — make the API call
    try:
        var_LookupResp = requests.get(f"{var_BaseUrl}/{var_ProductId}", timeout=5)

        if var_LookupResp.status_code == 404:
            # The server was reachable but the product wasn't found
            print(f"  Product not found (ID {var_ProductId}).")
            log_error("lookup_product", "HTTPError", f"404 Not Found for product ID {var_ProductId}")
        elif var_LookupResp.status_code == 200:
            var_ProdData = var_LookupResp.json()
            print(f"  ✓ Product: {var_ProdData['title']}  |  Price: ${var_ProdData['price']}")
        else:
            print(f"  Unexpected status code: {var_LookupResp.status_code}")

    except requests.exceptions.ConnectionError:
        print("  Connection failed. Please check your internet.")
        log_error("lookup_product", "ConnectionError", "Could not reach dummyjson.com")
    except requests.exceptions.Timeout:
        print("  Request timed out. Try again later.")
        log_error("lookup_product", "Timeout", "Lookup request exceeded 5 seconds")
    except Exception as var_LookupErr:
        print(f"  Unexpected error: {var_LookupErr}")
        log_error("lookup_product", "Exception", str(var_LookupErr))


# =============================================================================
# TASK 4 — Logging to File
# =============================================================================
# Intentionally trigger two logged errors to prove the logger works:
# 1. A ConnectionError from a genuinely unreachable URL
# 2. An HTTP 404 from requesting product ID 999 (which doesn't exist)
# Then print the full log file.
# =============================================================================


# --- Trigger 1: ConnectionError — unreachable URL ---

print("\n  Triggering a ConnectionError by hitting an unreachable host...")
try:
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
except requests.exceptions.ConnectionError as var_ConnErr:
    print("  Connection failed. Please check your internet.")
    log_error("trigger_connection_error", "ConnectionError", str(var_ConnErr)[:80])
except requests.exceptions.Timeout:
    print("  Request timed out.")
    log_error("trigger_connection_error", "Timeout", "Request exceeded 5 seconds")
except Exception as var_TriggerErr:
    print(f"  Error: {var_TriggerErr}")
    log_error("trigger_connection_error", "Exception", str(var_TriggerErr)[:80])

# --- Trigger 2: HTTP 404 — product ID 999 does not exist ---

print("  Requesting product ID 999 to trigger a 404 log entry...")
try:
    var_Resp999 = requests.get(f"{var_BaseUrl}/999", timeout=5)
    if var_Resp999.status_code != 200:
        # A 404 is NOT a Python exception — we detect it through status_code
        print(f"  Got HTTP {var_Resp999.status_code} — logging the error.")
        log_error("trigger_http_error", "HTTPError", f"{var_Resp999.status_code} Not Found for product ID 999")
    else:
        print("  Unexpectedly got a 200 response for product 999.")
except requests.exceptions.ConnectionError:
    print("  Connection failed.")
    log_error("trigger_http_error", "ConnectionError", "Could not reach dummyjson.com")
except Exception as var_Err999:
    print(f"  Error: {var_Err999}")
    log_error("trigger_http_error", "Exception", str(var_Err999)[:80])

# --- Print the full error log ---

try:
    with open("error_log.txt", "r", encoding="utf-8") as var_LogReadFile:
        var_LogContents = var_LogReadFile.read()
    print(var_LogContents)
except FileNotFoundError:
    print("  error_log.txt not found — no errors were logged.")

