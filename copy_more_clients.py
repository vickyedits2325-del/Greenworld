import os
from PIL import Image

output_dir = r"c:\Users\hi\Downloads\stitch_greenworld_premium_landscape_experience\assets\images\clients"
os.makedirs(output_dir, exist_ok=True)

sliced_dir = "sliced_all"

# Mappings for the new logos and additional panels
more_mappings = {
    # 1. Infra & Constructions (img_7)
    "img_7_panel_1.jpg": "infra_logo.jpg",         # Logo
    "img_7_panel_2.jpg": "villa_space_3.jpg",       # Villa walkway
    "img_7_panel_4.jpg": "villa_space_4.jpg",       # Villa facade close-up
    "img_7_panel_5.jpg": "villa_space_5.jpg",       # Villa path daylight
    "img_7_panel_6.jpg": "villa_space_6.jpg",       # Villa corner view
    "img_7_panel_7.jpg": "villa_space_7.jpg",       # Villa landscape pathway
    
    # 2. Telusa (img_8)
    "img_8_panel_1.jpg": "telusa_logo.jpg",         # Logo
    "img_8_panel_3.jpg": "telusa_space_3.jpg",       # Table arrangement
    "img_8_panel_4.jpg": "telusa_space_4.jpg",       # Booth dining seating
    "img_8_panel_5.jpg": "telusa_space_5.jpg",       # Corridor lights / plant decor
    
    # 3. Jamun (img_6)
    "img_6_panel_1.jpg": "jamun_logo.jpg",         # Logo
    "img_6_panel_2.jpg": "jamun_space_3.jpg",       # Dining tables pink wall
    "img_6_panel_3.jpg": "jamun_space_4.jpg",       # Exterior porch traditional
    "img_6_panel_5.jpg": "jamun_space_5.jpg",       # Traditional porch walkway
    "img_6_panel_6.jpg": "jamun_space_6.jpg",       # Cozy seating area
    
    # 4. Vaayu (img_9)
    "img_9_panel_1.jpg": "vaayu_logo.jpg",         # Logo
    "img_9_panel_2.jpg": "vaayu_space_3.jpg",       # Tractor / field layout
    "img_9_panel_5.jpg": "vaayu_space_4.jpg",       # Green fields and trees
    "img_9_panel_6.jpg": "vaayu_space_5.jpg",       # Farmland crop rows
    "img_9_panel_7.jpg": "vaayu_space_6.jpg",       # Farmland closer look
}

print("Upscaling and moving additional logo and space images...")
for src_name, dest_name in more_mappings.items():
    src_path = os.path.join(sliced_dir, src_name)
    dest_path = os.path.join(output_dir, dest_name)
    
    if os.path.exists(src_path):
        with Image.open(src_path) as img:
            w, h = img.size
            if w >= h:
                target_w = 1600
                target_h = int((target_w / w) * h)
            else:
                target_h = 1600
                target_w = int((target_h / h) * w)
            
            if w < target_w:
                upscaled_img = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
                upscaled_img.save(dest_path, "JPEG", quality=95)
                print(f"Upscaled: {src_name} -> {dest_name} ({w}x{h} -> {target_w}x{target_h})")
            else:
                img.save(dest_path, "JPEG", quality=95)
                print(f"Copied: {src_name} -> {dest_name} ({w}x{h})")
    else:
        print(f"Warning: Source file {src_path} not found.")

print("All additional logo and space images successfully moved and upscaled!")
