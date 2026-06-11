import os
from slice_collages import slice_collage

downloads_dir = r"C:\Users\hi\Downloads"
whatsapp_files = [f for f in os.listdir(downloads_dir) if f.startswith("WhatsApp Image 2026-05-26 at 8.30") and f.endswith(".jpeg")]
whatsapp_files.sort()

print(f"Slicing all {len(whatsapp_files)} files...")
for idx, f in enumerate(whatsapp_files):
    path = os.path.join(downloads_dir, f)
    slice_collage(path, "sliced_all", f"img_{idx+1}")
