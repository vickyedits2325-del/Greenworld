import os
from PIL import Image

downloads_dir = r"C:\Users\hi\Downloads"
whatsapp_files = [f for f in os.listdir(downloads_dir) if f.startswith("WhatsApp Image") and f.endswith(".jpeg")]
whatsapp_files.sort(key=lambda x: os.path.getmtime(os.path.join(downloads_dir, x)), reverse=True)

print(f"Found {len(whatsapp_files)} WhatsApp images:")
for f in whatsapp_files[:10]:
    p = os.path.join(downloads_dir, f)
    mtime = os.path.getmtime(p)
    size = os.path.getsize(p)
    try:
        with Image.open(p) as img:
            w, h = img.size
            print(f"File: {f} | Size: {size/1024:.1f} KB | Dimensions: {w}x{h} | Mtime: {mtime}")
    except Exception as e:
        print(f"Error opening {f}: {e}")
