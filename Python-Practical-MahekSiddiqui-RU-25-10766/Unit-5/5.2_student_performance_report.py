
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student dataset (25 students, 5 subjects)
data = {
    "Student": [
        "Aarav", "Priya", "Rahul", "Sneha", "Aman",
        "Neha", "Riya", "Karan", "Ananya", "Vikas",
        "Ishita", "Rohan", "Meera", "Arjun", "Kavya",
        "Dev", "Pooja", "Aditya", "Nisha", "Varun",
        "Simran", "Yash", "Tanya", "Kabir", "Diya"
    ],
    "Maths": [
        85, 92, 76, 88, 65, 95, 90, 72, 81, 58,
        87, 79, 93, 68, 84, 91, 74, 89, 96, 77,
        82, 69, 94, 86, 80
    ],
    "Physics": [
        78, 89, 82, 91, 70, 88, 94, 75, 85, 62,
        90, 83, 87, 72, 79, 95, 81, 86, 92, 74,
        88, 67, 90, 84, 78
    ],
    "Chemistry": [
        90, 85, 79, 92, 68, 91, 88, 80, 87, 65,
        94, 76, 89, 71, 83, 92, 78, 85, 95, 73,
        86, 70, 91, 88, 82
    ],
    "English": [
        82, 94, 85, 87, 74, 92, 89, 78, 91, 69,
        88, 81, 95, 76, 86, 90, 83, 92, 89, 80,
        93, 72, 87, 85, 91
    ],
    "Computer": [
        95, 91, 88, 94, 72, 96, 93, 82, 90, 67,
        92, 85, 97, 78, 89, 98, 84, 94, 96, 81,
        90, 75, 95, 92, 87
    ]
}

df = pd.DataFrame(data)

subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# Step 2: Calculate subject averages
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

# Step 3: Assign grades
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(calculate_grade)

print("===== STUDENT PERFORMANCE REPORT =====")
print(df.to_string(index=False))

print("\n===== SUBJECT AVERAGES =====")
subject_avg = df[subjects].mean()
print(subject_avg)

print("\n===== GRADE DISTRIBUTION =====")
grade_count = df["Grade"].value_counts().sort_index()
print(grade_count)

# Step 4: Create Matplotlib figure
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Chart 1: Grouped/Colored Bar Chart
bars = axes[0].bar(
    subjects,
    subject_avg.values
)

axes[0].set_title("Average Marks per Subject")
axes[0].set_xlabel("Subjects")
axes[0].set_ylabel("Average Marks")
axes[0].set_ylim(0, 110)
axes[0].grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    height = bar.get_height()
    axes[0].text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}",
        ha="center"
    )

# Chart 2: Pie Chart
axes[1].pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1 if value == grade_count.max() else 0
             for value in grade_count.values],
    startangle=90
)

axes[1].set_title("Grade Distribution")

# Chart 3: Histogram
axes[2].hist(
    df["Average"],
    bins=8,
    edgecolor="black"
)

axes[2].set_title("Distribution of Overall Percentage")
axes[2].set_xlabel("Overall Percentage")
axes[2].set_ylabel("Number of Students")
axes[2].grid(axis="y", linestyle="--", alpha=0.5)

# Step 5: Final layout and save
fig.suptitle(
    "MULTI-CHART STUDENT PERFORMANCE REPORT",
    fontsize=16
)

plt.tight_layout()

plt.savefig(
    "student_performance_report.png",
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved as student_performance_report.png")

plt.show()
