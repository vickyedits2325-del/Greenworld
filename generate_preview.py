import os

html_content = """<!DOCTYPE html>
<html>
<head>
    <title>Image Slicing Preview</title>
    <style>
        body { font-family: sans-serif; background: #222; color: #fff; padding: 20px; }
        .group { border: 1px solid #444; padding: 15px; margin-bottom: 20px; border-radius: 8px; }
        h3 { margin-top: 0; }
        .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 10px; }
        .item { text-align: center; background: #333; padding: 10px; border-radius: 4px; }
        img { max-width: 100%; height: auto; border-radius: 4px; }
        .size { font-size: 12px; color: #aaa; margin-top: 5px; }
    </style>
</head>
<body>
    <h1>Sliced Image Panels</h1>
"""

sliced_dir = "sliced_all"
# Let's find all jpgs in sliced_dir
files = [f for f in os.listdir(sliced_dir) if f.endswith(".jpg")]
# Group by img prefix (e.g. img_1, img_2, etc.)
groups = {}
for f in files:
    prefix = f.split("_panel")[0]
    if prefix not in groups:
        groups[prefix] = []
    groups[prefix].append(f)

# Sort groups
for prefix in sorted(groups.keys(), key=lambda x: int(x.split("_")[1])):
    html_content += f'<div class="group"><h3>Source Image: {prefix} ({len(groups[prefix])} panels)</h3><div class="grid">'
    # Sort panels numerically
    panels = sorted(groups[prefix], key=lambda x: int(x.split("panel_")[1].split(".jpg")[0]))
    for p in panels:
        p_path = os.path.join(sliced_dir, p)
        html_content += f"""
        <div class="item">
            <img src="{p_path}" alt="{p}">
            <div class="size">{p}</div>
        </div>
        """
    html_content += "</div></div>"

html_content += """
</body>
</html>
"""

with open("preview_sliced.html", "w") as f:
    f.write(html_content)

print("Preview HTML generated at preview_sliced.html")
