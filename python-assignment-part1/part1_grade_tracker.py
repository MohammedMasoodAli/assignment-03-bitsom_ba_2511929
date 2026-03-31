# ================================
# Assignment: Student Grade Tracker
# ================================


# =========================================================
# Task 1 — Data Parsing & Profile Cleaning
# =========================================================

# raw data given in question
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma", "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "   Priya Nair  ", "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA", "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ", "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

students_cleaned = []

print("\n--- Task 1 Output ---\n")

for s in raw_students:
    # fixing name format (extra spaces + case issue)
    name = s["name"].strip().title()
    
    # roll number was string so converting to int
    roll = int(s["roll"])
    
    # splitting marks string and making it list of integers
    marks_list = [int(x.strip()) for x in s["marks_str"].split(",")]
    
    # checking if name has only alphabets (no numbers or symbols) cuz its name
    valid = all(word.isalpha() for word in name.split())
    
    if valid:
        status = "✓ Valid name"
    else:
        status = "✗ Invalid name"
    
    students_cleaned.append({
        "name": name,
        "roll": roll,
        "marks": marks_list
    })
    
    # printing profile
    print("=" * 35)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks_list}")
    print(status)
    print("=" * 35)

# special requirement for roll 103
for s in students_cleaned:
    if s["roll"] == 103:
        print("\nSpecial Case (Roll 103):")
        print(s["name"].upper())
        print(s["name"].lower())

# storing cleaned data separately to use later

# =========================================================
# Task 2 — Marks Analysis (Loops & Conditionals)
# =========================================================

print("\n--- Task 2 Output ---\n")

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# function to assign grade
def get_grade(m):
    if m >= 90:
        return "A+"
    elif m >= 80:
        return "A"
    elif m >= 70:
        return "B"
    elif m >= 60:
        return "C"
    else:
        return "F"

# printing subject-wise marks
for i in range(len(subjects)):
    print(f"{subjects[i]} : {marks[i]} -> {get_grade(marks[i])}")

# calculations
total_marks = sum(marks)
average_marks = round(total_marks / len(marks), 2)

print("\nTotal Marks:", total_marks)
print("Average Marks:", average_marks)

# highest and lowest
max_m = max(marks)
min_m = min(marks)

for i in range(len(marks)):
    if marks[i] == max_m:
        print("Highest:", subjects[i], max_m)
    if marks[i] == min_m:
        print("Lowest:", subjects[i], min_m)

# while loop for adding new subjects
print("\nAdd new subjects (type 'done' to stop):")

count = 0

while True:
    sub = input("Enter subject: ")
    
    if sub.lower() == "done":
        break
    
    mark_input = input("Enter marks: ")
    
    if not mark_input.isdigit():
        print("Invalid input!")
        continue
    
    mark = int(mark_input)
    
    if mark < 0 or mark > 100:
        print("Marks should be between 0 and 100")
        continue
    
    subjects.append(sub)
    marks.append(mark)
    count += 1

new_avg = round(sum(marks) / len(marks), 2)

print("Subjects added:", count)
print("Updated Average:", new_avg)



# =========================================================
# Task 3 — Class Performance Summary
# =========================================================

print("\n--- Task 3 Output ---\n")

class_data = [
    ("Ayesha Sharma", [88, 72, 95, 60, 78]),
    ("Rohit Verma", [55, 68, 49, 72, 61]),
    ("Priya Nair", [91, 85, 88, 94, 79]),
    ("Karan Mehta", [40, 55, 38, 62, 50]),
    ("Sneha Pillai", [75, 80, 70, 68, 85])
]

print("Name\t\tAverage\tStatus")
print("-" * 40)

pass_count = 0
fail_count = 0
topper = ""
top_avg = 0
total_avg_sum = 0

for name, marks_list in class_data:
    avg = round(sum(marks_list) / len(marks_list), 2)
    total_avg_sum += avg
    
    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1
    
    if avg > top_avg:
        top_avg = avg
        topper = name
    
    print(f"{name}\t{avg}\t{status}")

class_avg = round(total_avg_sum / len(class_data), 2)

print("\nPassed:", pass_count)
print("Failed:", fail_count)
print("Topper:", topper, top_avg)
print("Class Average:", class_avg)



# =========================================================
# Task 4 — String Manipulation Utility
# =========================================================

print("\n--- Task 4 Output ---\n")

essay = "   python is a versatile language. it supports object oriented programming. python is widely used in data science.   "

# step 1
clean_essay = essay.strip().lower()
print("Clean Essay:", clean_essay)

# step 2
print("\nTitle Case:", clean_essay.title())

# step 3
count = clean_essay.count("python")
print("\n'python' count:", count)

# step 4
replaced = clean_essay.replace("python", "Python 🐍")
print("\nReplaced Text:", replaced)

# step 5
sentences = clean_essay.split(". ")
print("\nSentences List:", sentences)

# step 6
print("\nFormatted Sentences:")
for i, s in enumerate(sentences, start=1):
    if not s.endswith("."):
        s += "."
    print(f"{i}. {s}")