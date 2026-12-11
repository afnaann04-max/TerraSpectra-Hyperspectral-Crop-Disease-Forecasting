
from pathlib import Path
from collections import defaultdict
import re
import csv

DATASET_PATH = Path("data/rice_sheath_blight/raw/SBSeverity")
OUTPUT_PATH = Path("reports/rice_filename_inventory.csv")

records = []

# Expected filename pattern:
# IMG_106@18FEB25-KTK.JPG

pattern = re.compile(
    r"^IMG_(?P<image_number>\d+)@"
    r"(?P<date>[^-]+)-"
    r"(?P<location>.+)$",
    re.IGNORECASE
)

for stage_num in range(1, 7):
    folder = DATASET_PATH / f"Stage-{stage_num}"

    for path in folder.iterdir():
        if path.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue

        name = path.stem
        match = pattern.match(name)

        if match:
            image_number = match.group("image_number")
            date = match.group("date")
            location = match.group("location")
            status = "Matched"
        else:
            image_number = ""
            date = ""
            location = ""
            status = "Unmatched"

        records.append({
            "stage": f"Stage-{stage_num}",
            "filename": path.name,
            "image_number": image_number,
            "date": date,
            "location": location,
            "pattern_status": status
        })

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

# Group by normalized image number and location
groups = defaultdict(list)

for record in records:
    if record["pattern_status"] == "Matched":

        normalized_location = re.sub(
            r"\s+\(\d+\)$",
            "",
            record["location"]
        ).strip().upper()

        key = (
            record["image_number"],
            normalized_location
        )

        groups[key].append(record)



# Compare different grouping methods

raw_groups = defaultdict(list)
groups_with_date = defaultdict(list)
normalized_groups = defaultdict(list)

for record in records:
    if record["pattern_status"] == "Matched":

        image_number = record["image_number"]
        location = record["location"]

        # Original grouping without normalization
        raw_key = (image_number, location)
        raw_groups[raw_key].append(record)

        # Group using image number, date and location
        date_key = (image_number, record["date"], location)
        groups_with_date[date_key].append(record)

        # Normalize filename-copy suffix
        normalized_location = re.sub(
            r"\s+\(\d+\)$", "", location
        ).strip().upper()

        normalized_key = (image_number, normalized_location)
        normalized_groups[normalized_key].append(record)

print("\nGROUPING METHOD COMPARISON")
print("-" * 40)
print("Original image number + location:", len(raw_groups))
print("Image number + date + location:", len(groups_with_date))
print("Normalized image number + location:", len(normalized_groups))

# Additional checks using normalized groups
repeated_normalized = [
    items for items in normalized_groups.values()
    if len(items) > 1
]

multi_date_groups = sum(
    len(set(item["date"] for item in items)) > 1
    for items in normalized_groups.values()
)

cross_stage_groups = sum(
    len(set(item["stage"] for item in items)) > 1
    for items in normalized_groups.values()
)

print("\nNORMALIZED GROUP DETAILS")
print("-" * 40)
print("Repeated groups:", len(repeated_normalized))
print("Groups appearing across multiple dates:", multi_date_groups)
print("Groups appearing across multiple stages:", cross_stage_groups)
