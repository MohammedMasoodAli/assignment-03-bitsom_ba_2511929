# ==============================
# IMPORT LIBRARIES
# ==============================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# ==============================
# LOAD DATA
# ==============================
df = pd.read_csv("students.csv")

# ==============================
# checking dataset basic info
# ==============================

print("\nShowing first few records")
print(df.head())

print("\n--- Shape ---")
print(df.shape)

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Summary Statistics ---")
print(df.describe())

print("\n--- Pass/Fail Count ---")
print(df['passed'].value_counts())

# Average score per subject for pass vs fail
subject_cols = ['math', 'science', 'english', 'history', 'pe']

print("\n--- Average Scores (Pass) ---")
print(df[df['passed'] == 1][subject_cols].mean())

print("\n--- Average Scores (Fail) ---")
print(df[df['passed'] == 0][subject_cols].mean())

# Highest average student
df['avg_score'] = df[subject_cols].mean(axis=1)

top_student = df.loc[df['avg_score'].idxmax()]

print("\n--- Top Student ---")
print(top_student['name'], top_student['avg_score'])


# ==============================
# TASK 2 — MATPLOTLIB
# ==============================

# 1. Bar Chart
avg_scores = df[subject_cols].mean()

plt.figure()
avg_scores.plot(kind='bar')
plt.title("Average Score per Subject")
plt.xlabel("Subjects")
plt.ylabel("Score")
plt.savefig("plot1_bar.png")
plt.show()

# 2. Histogram
plt.figure()
plt.hist(df['math'], bins=5)
mean_math = df['math'].mean()
plt.axvline(mean_math, linestyle='dashed')
plt.title("Math Score Distribution")
plt.xlabel("Math Score")
plt.ylabel("Frequency")
plt.savefig("plot2_hist.png")
plt.show()

# 3. Scatter Plot
plt.figure()
pass_df = df[df['passed'] == 1]
fail_df = df[df['passed'] == 0]

plt.scatter(pass_df['study_hours_per_day'], pass_df['avg_score'], label='Pass')
plt.scatter(fail_df['study_hours_per_day'], fail_df['avg_score'], label='Fail')

plt.xlabel("Study Hours")
plt.ylabel("Average Score")
plt.title("Study Hours vs Avg Score")
plt.legend()
plt.savefig("plot3_scatter.png")
plt.show()

# 4. Box Plot
plt.figure()
pass_att = pass_df['attendance_pct']
fail_att = fail_df['attendance_pct']

plt.boxplot([pass_att, fail_att], labels=['Pass', 'Fail'])
plt.title("Attendance Comparison")
plt.savefig("plot4_box.png")
plt.show()

# 5. Line Plot
plt.figure()
plt.plot(df['name'], df['math'], marker='o', label='Math')
plt.plot(df['name'], df['science'], marker='x', label='Science')

plt.xticks(rotation=45)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Math vs Science Scores")
plt.legend()
plt.savefig("plot5_line.png")
plt.show()


# ==============================
# TASK 3 — SEABORN
# ==============================

# 1. Bar Plot
fig, ax = plt.subplots(1, 2)

sns.barplot(data=df, x='passed', y='math', ax=ax[0])
ax[0].set_title("Math Score vs Pass")

sns.barplot(data=df, x='passed', y='science', ax=ax[1])
ax[1].set_title("Science Score vs Pass")

plt.savefig("plot6_seaborn_bar.png")
plt.show()

# 2. Scatter + Regression
plt.figure()

sns.scatterplot(data=df, x='attendance_pct', y='avg_score', hue='passed')

sns.regplot(data=df[df['passed'] == 1],
            x='attendance_pct', y='avg_score',
            scatter=False, label='Pass')

sns.regplot(data=df[df['passed'] == 0],
            x='attendance_pct', y='avg_score',
            scatter=False, label='Fail')

plt.legend()
plt.title("Attendance vs Avg Score")
plt.savefig("plot7_seaborn_scatter.png")
plt.show()

# COMMENT (VERY IMPORTANT FOR MARKS)
# Seaborn made visualization easier and cleaner with built-in styling,
# while Matplotlib required more manual customization and coding effort.


# ==============================
# TASK 4 — MACHINE LEARNING
# ==============================

# Features and Target
X = df[['math', 'science', 'english', 'history', 'pe', 'attendance_pct', 'study_hours_per_day']]
y = df['passed']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
model = LogisticRegression()
model.fit(X_train_scaled, y_train)

# Training accuracy
train_acc = model.score(X_train_scaled, y_train)
print("\nTraining Accuracy:", train_acc)

# Testing
y_pred = model.predict(X_test_scaled)
test_acc = accuracy_score(y_test, y_pred)

print("Test Accuracy:", test_acc)

# Detailed results
print("\n--- Predictions ---")
for i in range(len(y_test)):
    name = df.loc[X_test.index[i], 'name']
    actual = y_test.iloc[i]
    pred = y_pred[i]
    result = "Correct" if actual == pred else "Wrong"
    print(name, actual, pred, result)


# ==============================
# FEATURE IMPORTANCE
# ==============================

coeffs = model.coef_[0]
features = X.columns

importance = pd.Series(coeffs, index=features).sort_values(key=abs, ascending=False)

print("\n--- Feature Importance ---")
print(importance)

plt.figure()
importance.plot(kind='barh')
plt.title("Feature Importance")
plt.savefig("plot8_feature_importance.png")
plt.show()


# ==============================
# BONUS — NEW STUDENT
# ==============================

new_student = [[75, 70, 68, 65, 80, 82, 3.2]]

new_scaled = scaler.transform(new_student)

prediction = model.predict(new_scaled)
probability = model.predict_proba(new_scaled)

print("\nNew Student Prediction:", "Pass" if prediction[0] == 1 else "Fail")
print("Probability:", probability)