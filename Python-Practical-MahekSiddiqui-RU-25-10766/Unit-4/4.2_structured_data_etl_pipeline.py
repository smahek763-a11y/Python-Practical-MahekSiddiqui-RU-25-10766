
import csv
import json
import xml.etree.ElementTree as ET
import html

# Step 1: Create sample CSV file
students = [
    ["ID", "Name", "Category", "Score"],
    [1, "Aarav", "AIML", 85],
    [2, "Priya", "CSE", 92],
    [3, "Rahul", "AIML", 76],
    [4, "Sneha", "IT", 88],
    [5, "Aman", "CSE", 65],
    [6, "Neha", "IT", 95],
    [7, "Riya", "AIML", 90],
    [8, "Karan", "CSE", 72],
    [9, "Ananya", "IT", 81],
    [10, "Vikas", "AIML", 58]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV file created successfully!")

# Step 2: Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        records.append(row)

# Step 3: Calculate summary statistics
scores = [record["Score"] for record in records]

mean_score = sum(scores) / len(scores)
minimum_score = min(scores)
maximum_score = max(scores)
total_records = len(records)

print("\n===== SUMMARY STATISTICS =====")
print("Total Records:", total_records)
print("Mean Score:", round(mean_score, 2))
print("Minimum Score:", minimum_score)
print("Maximum Score:", maximum_score)

# Step 4: Group records by category
category_count = {}

for record in records:
    category = record["Category"]

    if category not in category_count:
        category_count[category] = 0

    category_count[category] += 1

print("\n===== CATEGORY WISE COUNT =====")

for category, count in category_count.items():
    print(category, ":", count)

# Step 5: Filter records using threshold
threshold = float(input("\nEnter minimum score threshold: "))

filtered_records = [
    record for record in records
    if record["Score"] >= threshold
]

print("\n===== FILTERED RECORDS =====")

for record in filtered_records:
    print(record)

# Step 6: Export data to JSON
with open("output.json", "w") as file:
    json.dump(filtered_records, file, indent=4)

print("\nJSON file generated successfully!")

# Step 7: Export data to XML
root = ET.Element("Students")

for record in filtered_records:
    student = ET.SubElement(root, "Student")

    for key, value in record.items():
        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")

tree.write("output.xml", encoding="utf-8", xml_declaration=True)

print("XML file generated successfully!")

# Step 8: Generate HTML report
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Student ETL Report</title>
    
<style>
    body {{
        font-family: Arial;
        margin: 30px;
        background-color: #f4f4f4;
    }}

    h1, h2 {{
        color: #234;
    }}

    table {{
        border-collapse: collapse;
        width: 80%;
        background: white;
    }}

    th, td {{
        border: 1px solid black;
        padding: 10px;
        text-align: center;
    }}

    th {{
        background-color: lightblue;
    }}
</style>

</head>
<body>

<h1>Student Data ETL Report</h1>

<h2>Summary Statistics</h2>
<p>Total Records: {}</p>
<p>Mean Score: {}</p>
<p>Minimum Score: {}</p>
<p>Maximum Score: {}</p>

<h2>Category Count</h2>
<ul>
{}
</ul>

<h2>Filtered Student Records</h2>

<table>
<tr>
    <th>ID</th>
    <th>Name</th>
    <th>Category</th>
    <th>Score</th>
</tr>
""".format(
    total_records,
    round(mean_score, 2),
    minimum_score,
    maximum_score,
    "\n".join(
        f"<li>{html.escape(category)}: {count}</li>"
        for category, count in category_count.items()
    )
)

for record in filtered_records:
    html_content += """
    <tr>
        <td>{}</td>
        <td>{}</td>
        <td>{}</td>
        <td>{}</td>
    </tr>
    """.format(
        record["ID"],
        html.escape(record["Name"]),
        html.escape(record["Category"]),
        record["Score"]
    )

html_content += """
</table>
</body>
</html>
"""

with open("report.html", "w") as file:
    file.write(html_content)

print("HTML report generated successfully!")

print("\n===== ETL PIPELINE COMPLETED =====")
print("Generated Files:")
print("1. students.csv")
print("2. output.json")
print("3. output.xml")
print("4. report.html")
