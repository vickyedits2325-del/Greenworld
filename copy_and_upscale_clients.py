import os
import shutil
from PIL import Image

# Output directory
output_dir = r"c:\Users\hi\Downloads\stitch_greenworld_premium_landscape_experience\assets\images\clients"
os.makedirs(output_dir, exist_ok=True)

# Sliced directory where images were temporarily saved
sliced_dir = "sliced_all"

# Define mapping: source filename -> clean destination filename
# We will upscale each image to a high resolution (at least 1200px wide or 1000px high)
mappings = {
    # Ananda / अ
    "img_3_panel_2.jpg": "ananda_logo.jpg",       # Logo
    "img_3_panel_1.jpg": "ananda_space_1.jpg",     # Dining room
    "img_3_panel_3.jpg": "ananda_space_2.jpg",     # Pathway with plants
    "img_3_panel_6.jpg": "ananda_space_3.jpg",     # Water feature
    "img_3_panel_5.jpg": "ananda_space_4.jpg",     # Dining tables at night
    
    # Firewater
    "img_5_panel_1.jpg": "firewater_logo.jpg",     # Logo
    "img_5_panel_2.jpg": "firewater_space_1.jpg",   # Bar ceiling lights
    "img_5_panel_4.jpg": "firewater_space_2.jpg",   # Corridor with orange chairs
    "img_5_panel_6.jpg": "firewater_space_3.jpg",   # Cozy dining tables with lamps
    "img_5_panel_7.jpg": "firewater_space_4.jpg",   # Cozy dining tables close up
    
    # The Happy Yard
    "img_4_panel_2.jpg": "happyyard_logo.jpg",     # Logo
    "img_4_panel_1.jpg": "happyyard_space_1.jpg",   # Building exterior
    "img_4_panel_4.jpg": "happyyard_space_2.jpg",   # Outdoor tables
    "img_4_panel_7.jpg": "happyyard_space_3.jpg",   # Indoor corridor balcony
    
    # Feu
    "img_2_panel_1.jpg": "feu_space_1.jpg",         # Entrance
    "img_2_panel_5.jpg": "feu_space_2.jpg",         # Terracotta dining room
    
    # Terrài
    "img_2_panel_6.jpg": "terrai_space_1.jpg",       # Entrance
    
    # Jamun
    "img_2_panel_7.jpg": "jamun_space_1.jpg",       # Glass roof dining
    "img_6_panel_4.jpg": "jamun_space_2.jpg",       # Red wall dining
    
    # Telusa
    "img_8_panel_2.jpg": "telusa_space_1.jpg",       # Tables close up
    "img_8_panel_6.jpg": "telusa_space_2.jpg",       # Dining room tables
    
    # Vaayu
    "img_9_panel_3.jpg": "vaayu_space_1.jpg",       # Plantation / Greenhouse
    "img_9_panel_4.jpg": "vaayu_space_2.jpg",       # Outdoor fields / garden
    
    # Luxury Gardens
    "img_1_panel_4.jpg": "garden_space_1.jpg",       # Lawn path diagonal
    "img_1_panel_7.jpg": "garden_space_2.jpg",       # Stepping stones garden
    "img_1_panel_10.jpg": "garden_space_3.jpg",     # Pool vines
    
    # Gated Villa Community
    "img_7_panel_3.jpg": "villa_space_1.jpg",       # Villa exterior
    "img_7_panel_8.jpg": "villa_space_2.jpg",       # Villa gardens
}

print("Upscaling and moving selected images...")
for src_name, dest_name in mappings.items():
    src_path = os.path.join(sliced_dir, src_name)
    dest_path = os.path.join(output_dir, dest_name)
    
    if os.path.exists(src_path):
        with Image.open(src_path) as img:
            w, h = img.size
            # We want to upscale the image to make it sharper and high quality.
            # Let's target a width of 1600px for landscape, or height of 1200px for portrait.
            if w >= h:
                target_w = 1600
                target_h = int((target_w / w) * h)
            else:
                target_h = 1600
                target_w = int((target_h / h) * w)
            
            # If the image is already larger than target, don't upscale
            if w < target_w:
                upscaled_img = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
                upscaled_img.save(dest_path, "JPEG", quality=95)
                print(f"Upscaled and copied: {src_name} -> {dest_name} ({w}x{h} -> {target_w}x{target_h})")
            else:
                img.save(dest_path, "JPEG", quality=95)
                print(f"Copied (no upscale needed): {src_name} -> {dest_name} ({w}x{h})")
    else:
        print(f"Warning: Source file {src_path} not found.")

print("All selected images successfully moved and upscaled!")
