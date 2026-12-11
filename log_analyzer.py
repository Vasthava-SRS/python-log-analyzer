from collections import Counter
from pathlib import Path

folder = Path(__file__).resolve().parent
log_path = folder / "sample.log"
report_path = folder / "report.txt"

if not log_path.exists():
    print("Couldn't find sample.log. Put it in the same folder as this program.")
    raise SystemExit(1)

level_counts = Counter()
error_counts = Counter()
skipped_lines = 0

for line in log_path.read_text(encoding="utf-8").splitlines():
    parts = line.split(maxsplit=3)

    # Each valid line needs a date, time, level, and message.
    if len(parts) < 4 or parts[2] not in ("INFO", "WARNING", "ERROR"):
        skipped_lines += 1
        continue

    level = parts[2]
    message = parts[3]
    level_counts[level] += 1

    if level == "ERROR":
        error_counts[message] += 1

report_lines = [
    "Log Analysis Report",
    "===================",
    f"INFO: {level_counts['INFO']}",
    f"WARNING: {level_counts['WARNING']}",
    f"ERROR: {level_counts['ERROR']}",
    "",
    "Most common errors:",
]

if error_counts:
    for message, count in error_counts.most_common(5):
        report_lines.append(f"- {message} ({count})")
else:
    report_lines.append("- No errors found")

report_lines.append(f"\nSkipped malformed lines: {skipped_lines}")

report = "\n".join(report_lines)
print(report)

report_path.write_text(report + "\n", encoding="utf-8")
print("\nSaved the report to report.txt")