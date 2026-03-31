# ================================
# Assignment Part 3
# Product Explorer & Error Logger
# ================================

import requests
from datetime import datetime

# --------------------------------
# Task 1 — File Read & Write Basics
# --------------------------------

def task1_file_operations():
    try:
        # Writing initial content
        with open("python_notes.txt", "w", encoding="utf-8") as f:
            f.write("Topic 1: Variables store data. Python is dynamically typed.\n")
            f.write("Topic 2: Lists are ordered and mutable.\n")
            f.write("Topic 3: Dictionaries store key-value pairs.\n")
            f.write("Topic 4: Loops automate repetitive tasks.\n")
            f.write("Topic 5: Exception handling prevents crashes.\n")
        print("File written successfully.")

        # Appending custom lines (you can modify these)
        with open("python_notes.txt", "a", encoding="utf-8") as f:
            f.write("Topic 6: Functions help reuse code.\n")
            f.write("Topic 7: APIs allow communication between systems.\n")
        print("Lines appended.")

        # Reading file
        with open("python_notes.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        print("\n--- File Content ---")
        for i, line in enumerate(lines, start=1):
            print(f"{i}. {line.strip()}")

        print(f"\nTotal lines: {len(lines)}")

        # Keyword search
        keyword = input("Enter keyword to search: ").lower()
        found = False

        for line in lines:
            if keyword in line.lower():
                print(line.strip())
                found = True

        if not found:
            print("No matching lines found.")

    except Exception as e:
        print("Error in Task 1:", e)


# --------------------------------
# Task 2 — API Integration
# --------------------------------

BASE_URL = "https://dummyjson.com/products"

def fetch_products():
    try:
        res = requests.get(f"{BASE_URL}?limit=20", timeout=5)
        data = res.json()["products"]

        print("\n--- Product List ---")
        print("ID | Title | Category | Price | Rating")

        for p in data:
            print(f"{p['id']} | {p['title']} | {p['category']} | {p['price']} | {p['rating']}")

        return data

    except requests.exceptions.ConnectionError:
        print("Connection failed. Check internet.")
    except requests.exceptions.Timeout:
        print("Request timed out.")
    except Exception as e:
        print("Unexpected error:", e)


def filter_sort_products(products):
    filtered = [p for p in products if p["rating"] >= 4.5]
    sorted_list = sorted(filtered, key=lambda x: x["price"], reverse=True)

    print("\n--- Filtered & Sorted ---")
    for p in sorted_list:
        print(f"{p['title']} - ${p['price']} (Rating: {p['rating']})")


def get_laptops():
    try:
        res = requests.get(f"{BASE_URL}/category/laptops", timeout=5)
        data = res.json()["products"]

        print("\n--- Laptops ---")
        for p in data:
            print(f"{p['title']} - ${p['price']}")

    except Exception as e:
        print("Error fetching laptops:", e)


def add_product():
    try:
        payload = {
            "title": "My Custom Product",
            "price": 999,
            "category": "electronics",
            "description": "Created via API"
        }

        res = requests.post(f"{BASE_URL}/add", json=payload, timeout=5)
        print("\nPOST Response:", res.json())

    except Exception as e:
        print("Error in POST:", e)


# --------------------------------
# Task 3 — Exception Handling
# --------------------------------

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"


def read_file_safe(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")


def lookup_product():
    while True:
        user_input = input("Enter product ID (1-100) or 'quit': ")

        if user_input.lower() == "quit":
            break

        if not user_input.isdigit():
            print("Invalid input. Enter a number.")
            continue

        pid = int(user_input)

        if pid < 1 or pid > 100:
            print("Out of range.")
            continue

        try:
            res = requests.get(f"{BASE_URL}/{pid}", timeout=5)

            if res.status_code == 404:
                print("Product not found.")
            else:
                data = res.json()
                print(f"{data['title']} - ${data['price']}")

        except Exception as e:
            print("Error:", e)


# --------------------------------
# Task 4 — Logging
# --------------------------------

def log_error(func_name, error_msg):
    with open("error_log.txt", "a") as f:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{time}] ERROR in {func_name}: {error_msg}\n")


def trigger_errors():
    # Connection error
    try:
        requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=3)
    except Exception as e:
        log_error("fetch_products", str(e))

    # 404 error manually logged
    try:
        res = requests.get(f"{BASE_URL}/999", timeout=5)
        if res.status_code != 200:
            log_error("lookup_product", f"HTTP {res.status_code}")
    except Exception as e:
        log_error("lookup_product", str(e))


def show_logs():
    try:
        with open("error_log.txt", "r") as f:
            print("\n--- Error Log ---")
            print(f.read())
    except:
        print("No logs found.")


# --------------------------------
# MAIN EXECUTION
# --------------------------------

if __name__ == "__main__":
    task1_file_operations()

    products = fetch_products()
    if products:
        filter_sort_products(products)

    get_laptops()
    add_product()

    print("\n--- Safe Divide Tests ---")
    print(safe_divide(10, 2))
    print(safe_divide(10, 0))
    print(safe_divide("ten", 2))

    print("\n--- File Read Safe ---")
    print(read_file_safe("python_notes.txt"))
    print(read_file_safe("ghost_file.txt"))

    lookup_product()

    trigger_errors()
    show_logs()