import zipfile
import os
import hashlib
from collections import defaultdict

zip_path = os.path.join(
    os.environ["USERPROFILE"],
    "Downloads",
    "Dataset for Crop Pest and Disease Detection.zip"
)

prefix = "Dataset for Crop Pest and Disease Detection/Raw Data/CCMT Dataset/Maize/"
groups = defaultdict(list)

with zipfile.ZipFile(zip_path) as z:
    for name in z.namelist():
        if not name.lower().endswith(".jpg") or not name.startswith(prefix):
            continue

        parts = name[len(prefix):].split("/")
        if len(parts) != 2:
            continue

        disease, filename = parts

        with z.open(name) as f:
            digest = hashlib.sha256(f.read()).hexdigest()

        groups[digest].append((disease, name))

conflicts = [
    entries for entries in groups.values()
    if len(set(disease for disease, path in entries)) > 1
]

output_path = "reports/maize_raw_label_conflicts.txt"
os.makedirs("reports", exist_ok=True)

with open(output_path, "w", encoding="utf-8") as f:
    f.write("MAIZE RAW DATA - CROSS-CLASS EXACT DUPLICATES\n")
    f.write("=" * 70 + "\n")
    f.write(f"Total conflicting groups: {len(conflicts)}\n\n")

    for index, entries in enumerate(conflicts, 1):
        f.write(f"\nGROUP {index}\n")
        for disease, path in entries:
            f.write(f"Class: {disease} | File: {path}\n")

print("Conflicting groups:", len(conflicts))
print("Report saved to:", output_path)
print("\nFirst 5 groups:")
for index, entries in enumerate(conflicts[:5], 1):
    print(f"\nGROUP {index}")
    for disease, path in entries:
        print(f"  {disease}: {path}")
