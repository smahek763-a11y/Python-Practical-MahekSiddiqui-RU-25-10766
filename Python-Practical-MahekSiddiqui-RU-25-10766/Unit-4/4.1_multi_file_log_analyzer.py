
from datetime import datetime
from collections import Counter
import re

# Step 1: Create sample server log
log_entries = [
    "INFO Server started successfully",
    "INFO User admin logged in",
    "WARNING High memory usage detected",
    "ERROR Database connection failed",
    "INFO Request processed successfully",
    "INFO User guest logged in",
    "WARNING Disk space running low",
    "ERROR File not found",
    "INFO Backup completed successfully",
    "INFO Server running normally",
    "WARNING CPU usage is high",
    "ERROR Network connection lost",
    "INFO New user registered",
    "INFO Request processed successfully",
    "WARNING Memory usage critical",
    "ERROR Database timeout occurred",
    "INFO System update completed",
    "INFO User admin logged out",
    "WARNING Slow response detected",
    "ERROR Server configuration failed"
]

with open("server.log", "w") as file:
    for entry in log_entries:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} {entry}\n")

print("Sample server.log created successfully!")

# Step 2: Read log file
with open("server.log", "r") as file:
    lines = file.readlines()

# Step 3: Calculate statistics
total_lines = len(lines)
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_counter = Counter()

for line in lines:
    message = line[20:]
    words = re.findall(r"\b[a-zA-Z]+\b", message.lower())
    total_words += len(words)
    total_characters += len(line)

    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1

    word_counter.update(words)

# Step 4: Find top 5 frequent words
top_words = word_counter.most_common(5)

# Step 5: Generate formatted report
report = """
========== SERVER LOG ANALYSIS REPORT ==========

Total Lines: {}
Total Words: {}
Total Characters: {}

---------- SEVERITY REPORT ----------
INFO Messages: {}
WARNING Messages: {}
ERROR Messages: {}

---------- TOP 5 FREQUENT WORDS ----------
{}
================================================
""".format(
    total_lines,
    total_words,
    total_characters,
    severity_count["INFO"],
    severity_count["WARNING"],
    severity_count["ERROR"],
    "\n".join([f"{word}: {count}" for word, count in top_words])
)

with open("report.txt", "w") as file:
    file.write(report)

print(report)
print("Report saved in report.txt")

# Step 6: Append execution log to audit.txt
with open("audit.txt", "a") as file:
    file.write(
        f"Report generated at: {datetime.now()}\n"
    )

print("Execution details added to audit.txt")
