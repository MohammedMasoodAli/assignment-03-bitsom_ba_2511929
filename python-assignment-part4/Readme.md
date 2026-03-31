# 📊 Student Performance Analysis & Prediction

## 📌 Overview

This project analyzes student performance using a small dataset and builds a machine learning model to predict whether a student will pass or fail.

The workflow covers:

* Data exploration using Pandas
* Data visualization using Matplotlib & Seaborn
* Machine learning using Logistic Regression

---

## 📂 Dataset

The dataset (`students.csv`) contains performance details of 15 students.

### Features:

* Math, Science, English, History, PE scores
* Attendance percentage
* Study hours per day

### Target:

* `passed` → 1 (Pass), 0 (Fail)

---

## ⚙️ Tasks Performed

### 🔹 Task 1: Data Exploration

* Checked dataset structure and data types
* Generated summary statistics
* Compared pass vs fail students
* Found the student with the highest average score

---

### 🔹 Task 2: Data Visualization (Matplotlib)

Created the following plots:

1. Bar chart (average score per subject)
2. Histogram (math score distribution)
3. Scatter plot (study hours vs average score)
4. Box plot (attendance comparison)
5. Line plot (math vs science scores)

---

### 🔹 Task 3: Data Visualization (Seaborn)

* Bar plots comparing math & science scores (pass vs fail)
* Scatter plot with regression lines (attendance vs average score)

---

### 🔹 Task 4: Machine Learning

* Used Logistic Regression model
* Split data into training and testing sets
* Scaled features using StandardScaler
* Evaluated model accuracy
* Displayed predictions with actual vs predicted results

---

### ⭐ Bonus

* Predicted result for a new student
* Displayed prediction probability

---

## 📊 Output Files

The following plots are generated and saved:

* `plot1_bar.png`
* `plot2_hist.png`
* `plot3_scatter.png`
* `plot4_box.png`
* `plot5_line.png`
* `plot6_seaborn_bar.png`
* `plot7_seaborn_scatter.png`
* `plot8_feature_importance.png`

---

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn

---

## ▶️ How to Run

1. Clone the repository
2. Make sure `students.csv` is in the same folder
3. Run the notebook or Python file:

```bash
python part4_visualization_ml.py
```

---

## 💡 Key Learning

* Understood how data affects prediction outcomes
* Learned differences between Matplotlib and Seaborn
* Built a basic end-to-end ML pipeline

---

## 📎 Submission Notes

* All plots are saved as `.png` files
* Code is commented for clarity
* Repository is public and verified

---
