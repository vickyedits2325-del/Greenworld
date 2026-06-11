import os
import numpy as np
from PIL import Image

def slice_collage(image_path, output_dir, prefix):
    print(f"Slicing {image_path}...")
    img = Image.open(image_path)
    img_rgb = np.array(img)
    
    h, w, c = img_rgb.shape
    
    # We want to find rows and columns that are mostly white.
    # Let's define "white" as R > 240, G > 240, B > 240
    is_white = (img_rgb[:, :, 0] > 240) & (img_rgb[:, :, 1] > 240) & (img_rgb[:, :, 2] > 240)
    
    # Calculate fraction of white pixels in each row and column
    row_white_frac = np.mean(is_white, axis=1)
    col_white_frac = np.mean(is_white, axis=0)
    
    # Find rows and columns where white fraction is high (e.g., > 0.9)
    # This indicates a horizontal or vertical divider line.
    divider_rows = np.where(row_white_frac > 0.85)[0]
    divider_cols = np.where(col_white_frac > 0.85)[0]
    
    # Group continuous divider lines
    def group_indices(indices):
        if len(indices) == 0:
            return []
        groups = []
        current_group = [indices[0]]
        for x in indices[1:]:
            if x == current_group[-1] + 1:
                current_group.append(x)
            else:
                groups.append(current_group)
                current_group = [x]
        groups.append(current_group)
        return [(g[0], g[-1]) for g in groups]
    
    row_groups = group_indices(divider_rows)
    col_groups = group_indices(divider_cols)
    
    # Add borders as boundaries
    row_boundaries = [0]
    for g in row_groups:
        row_boundaries.append(g[0])
        row_boundaries.append(g[1] + 1)
    row_boundaries.append(h)
    
    col_boundaries = [0]
    for g in col_groups:
        col_boundaries.append(g[0])
        col_boundaries.append(g[1] + 1)
    col_boundaries.append(w)
    
    # row_boundaries and col_boundaries are lists of indices where segments start/end
    # Let's pair them up to get segment ranges
    row_ranges = [(row_boundaries[i], row_boundaries[i+1]) for i in range(0, len(row_boundaries), 2) if row_boundaries[i+1] > row_boundaries[i]]
    col_ranges = [(col_boundaries[i], col_boundaries[i+1]) for i in range(0, len(col_boundaries), 2) if col_boundaries[i+1] > col_boundaries[i]]
    
    print(f"Row ranges: {row_ranges}")
    print(f"Col ranges: {col_ranges}")
    
    # Now we slice the grid of rows and columns.
    # Note that some collages are not perfect grids (e.g. a vertical divider might only run through part of the height).
    # A simple grid slice works if dividers cross the entire image. If dividers are partial, we need a recursive slicing approach.
    # Let's implement a recursive slicer!
    
    def find_best_divider(box_x, box_y, box_w, box_h):
        # Slice the is_white array for the sub-box
        sub_white = is_white[box_y : box_y + box_h, box_x : box_x + box_w]
        
        # Calculate white fraction along rows and cols in this sub-box
        r_frac = np.mean(sub_white, axis=1)
        c_frac = np.mean(sub_white, axis=0)
        
        # Find peaks of white columns or rows
        # We look for a line of pixels that is >90% white across the box width/height
        r_peaks = np.where(r_frac > 0.90)[0]
        c_peaks = np.where(c_frac > 0.90)[0]
        
        # Let's filter out peaks near the edges of the box
        edge_margin = 15
        r_peaks = [p for p in r_peaks if edge_margin < p < box_h - edge_margin]
        c_peaks = [c for c in c_peaks if edge_margin < c < box_w - edge_margin]
        
        # If there are peaks, split by the most distinct one
        if len(c_peaks) > 0:
            # Find the middle of the best column peak group
            c_groups = group_indices(c_peaks)
            # Pick the group closest to the middle of the box or largest
            best_group = max(c_groups, key=lambda g: len(g))
            split_x = int((best_group[0] + best_group[1]) / 2)
            # return 'V' for vertical split, split coordinate relative to box
            return 'V', box_x + split_x, len(best_group)
        elif len(r_peaks) > 0:
            r_groups = group_indices(r_peaks)
            best_group = max(r_groups, key=lambda g: len(g))
            split_y = int((best_group[0] + best_group[1]) / 2)
            return 'H', box_y + split_y, len(best_group)
            
        return None
        
    panels = []
    
    def recursive_slice(box_x, box_y, box_w, box_h):
        # If the box is too small, ignore
        if box_w < 50 or box_h < 50:
            return
            
        divider = find_best_divider(box_x, box_y, box_w, box_h)
        if divider is None:
            # No dividers found, this is a panel!
            # Let's crop it and remove a tiny border to clean up residual white lines
            border_crop = 2
            crop_box = (
                box_x + border_crop,
                box_y + border_crop,
                box_x + box_w - border_crop,
                box_y + box_h - border_crop
            )
            # Verify the crop box is valid
            if crop_box[2] > crop_box[0] and crop_box[3] > crop_box[1]:
                panels.append(crop_box)
        else:
            split_type, coord, width = divider
            gap = int(width / 2) + 1
            if split_type == 'V':
                # Split vertically
                recursive_slice(box_x, box_y, coord - box_x - gap, box_h)
                recursive_slice(coord + gap, box_y, box_x + box_w - coord - gap, box_h)
            else:
                # Split horizontally
                recursive_slice(box_x, box_y, box_w, coord - box_y - gap)
                recursive_slice(box_x, coord + gap, box_w, box_y + box_h - coord - gap)
                
    recursive_slice(0, 0, w, h)
    
    print(f"Found {len(panels)} panels in {image_path}")
    
    # Save the panels
    os.makedirs(output_dir, exist_ok=True)
    saved_paths = []
    for idx, panel_box in enumerate(panels):
        panel_img = img.crop(panel_box)
        # Upscale using Lanczos
        # Let's upscale so that width is at least 1000px, or height at least 800px
        pw, ph = panel_img.size
        scale = max(2.0, 1000.0 / pw, 800.0 / ph)
        target_size = (int(pw * scale), int(ph * scale))
        
        # Upscale
        upscaled_img = panel_img.resize(target_size, Image.Resampling.LANCZOS)
        
        filename = f"{prefix}_panel_{idx+1}.jpg"
        save_path = os.path.join(output_dir, filename)
        upscaled_img.save(save_path, "JPEG", quality=92)
        saved_paths.append(save_path)
        print(f"  Saved: {filename} ({pw}x{ph} -> {target_size[0]}x{target_size[1]})")
        
    return saved_paths

if __name__ == "__main__":
    downloads_dir = r"C:\Users\hi\Downloads"
    # Test on the first image
    f = "WhatsApp Image 2026-05-26 at 8.30.31 PM.jpeg"
    slice_collage(os.path.join(downloads_dir, f), "sliced_test", "img1")
