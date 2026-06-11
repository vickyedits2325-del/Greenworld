import os
from PIL import Image

downloads_dir = r"C:\Users\hi\Downloads"
whatsapp_files = [f for f in os.listdir(downloads_dir) if f.startswith("WhatsApp Image") and f.endswith(".jpeg")]
whatsapp_files.sort(key=lambda x: os.path.getmtime(os.path.join(downloads_dir, x)), reverse=True)

# We want to identify the images. Let's save a summary of each image to a text file.
output_info = []
for idx, f in enumerate(whatsapp_files[:12]):
    p = os.path.join(downloads_dir, f)
    with Image.open(p) as img:
        # Check average colors of regions to identify what is what
        # Image 1 (अ) has golden-yellow/black logo in top right
        # Let's write a description of the image content based on color analysis
        w, h = img.size
        # Sample some pixels
        top_right_sample = img.crop((int(w*0.75), 0, w, int(h*0.25))).resize((1, 1)).getpixel((0, 0))
        center_sample = img.resize((1, 1)).getpixel((0, 0))
        output_info.append(f"File: {f}\nSize: {w}x{h}\nTop Right Color: {top_right_sample}\nCenter Color: {center_sample}\n---")

with open("image_analysis.txt", "w") as out:
    out.write("\n".join(output_info))

print("Image analysis written to image_analysis.txt")
