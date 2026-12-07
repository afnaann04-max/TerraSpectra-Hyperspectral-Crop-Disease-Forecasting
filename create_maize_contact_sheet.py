import zipfile
import os
import hashlib
from collections import defaultdict
from PIL import Image, ImageDraw
from io import BytesIO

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
            data = f.read()

        digest = hashlib.sha256(data).hexdigest()
        groups[digest].append((disease, name, data))

conflicts = [
    entries for entries in groups.values()
    if len(set(item[0] for item in entries)) > 1
]

selected = conflicts[:5]
thumb_w, thumb_h = 260, 220
sheet = Image.new("RGB", (thumb_w * 2, thumb_h * len(selected)), "white")
draw = ImageDraw.Draw(sheet)

for i, entries in enumerate(selected):
    for j, (disease, path, data) in enumerate(entries[:2]):
        img = Image.open(BytesIO(data)).convert("RGB")
        img.thumbnail((thumb_w - 20, 165))

        x = j * thumb_w
        y = i * thumb_h

        sheet.paste(img, (x + 10, y + 10))
        draw.text((x + 10, y + 180), disease, fill="black")
        draw.text((x + 10, y + 198), os.path.basename(path), fill="black")

os.makedirs("reports", exist_ok=True)
output = "reports/maize_conflict_contact_sheet.png"
sheet.save(output)

print("Contact sheet saved:", output)
