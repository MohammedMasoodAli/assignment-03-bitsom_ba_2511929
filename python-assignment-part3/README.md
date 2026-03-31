# Python Assignment – Part 3  
**File I/O, APIs & Exception Handling**

This project is part of my coursework where I built a small Python program that works with files, APIs, and handles errors properly.

---

## 📌 What this project does

The program performs multiple tasks:

- Writes and reads data from a text file  
- Fetches real product data from an API  
- Filters and sorts product information  
- Handles different types of errors without crashing  
- Logs errors into a separate file  

---

## 🧩 Tasks Covered

### Task 1 – File Handling
- Created a file called `python_notes.txt`
- Wrote basic Python topics into it
- Appended additional lines
- Read the file and displayed:
  - numbered lines
  - total line count
  - keyword search results

---

### Task 2 – API Integration
Used DummyJSON API:

- Fetched 20 products  
- Displayed them in table format  
- Filtered products with rating ≥ 4.5  
- Sorted them by price (descending)  
- Fetched laptop category products  
- Simulated adding a product using POST request  

---

### Task 3 – Exception Handling

Implemented safe error handling:

- `safe_divide(a, b)`
  - Handles divide by zero
  - Handles invalid data types  

- `read_file_safe(filename)`
  - Handles file not found error  
  - Uses `finally` block  

- Product lookup system:
  - Takes user input  
  - Validates input  
  - Handles invalid IDs and API errors  

---

### Task 4 – Logging System

- Created `error_log.txt`
- Logs errors with timestamp  
- Logged:
  - connection failure  
  - HTTP error (404)  

---

## ⚙️ How to Run

1. Install required library:
```bash
pip install requests

###Run the program:
python part3_api_files.py