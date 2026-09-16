import os
import glob
import sys
from PIL import Image

# Path to the compress_image folder
COMPRESS_DIR = os.path.dirname(os.path.abspath(__file__))


def rotate_left_90(image_path):
    """Rotate an image 90 degrees counter-clockwise (left) if it's currently in landscape orientation (width > height)."""
    try:
        if not os.path.exists(image_path):
            return False

        with Image.open(image_path) as img:
            w, h = img.size
            if w > h:
                # Rotate 90 degrees left (counter-clockwise) / 270 degrees clockwise
                rotated_img = img.rotate(90, expand=True)
                
                # Convert mode if necessary for JPEG saving
                if rotated_img.mode in ("RGBA", "P"):
                    rotated_img = rotated_img.convert("RGB")

                # Save rotated image back to same path
                rotated_img.save(image_path, "JPEG", quality=92, optimize=True)
                new_w, new_h = rotated_img.size
                print(f"  [Rotated 90° Left] {os.path.basename(image_path)}: Was {w}x{h} -> Now {new_w}x{new_h}")
                return True
            else:
                print(f"  [Already Portrait] {os.path.basename(image_path)} ({w}x{h})")
                return False
    except Exception as e:
        print(f"  [Error rotating {os.path.basename(image_path)}]: {e}")
        return False


def main():
    folder_arg = sys.argv[1] if len(sys.argv) > 1 else None
    
    if folder_arg:
        search_path = os.path.join(COMPRESS_DIR, folder_arg)
        print(f"Targeting specific folder: {search_path}")
    else:
        search_path = COMPRESS_DIR
        print(f"Targeting entire directory: {search_path}")

    supported_extensions = ("*.jpg", "*.jpeg", "*.png", "*.webp", "*.JPG", "*.JPEG", "*.PNG", "*.WEBP")
    image_files = []
    for ext in supported_extensions:
        image_files.extend(glob.glob(os.path.join(search_path, "**", ext), recursive=True))

    image_files = sorted(list(set(image_files)))
    print(f"Found {len(image_files)} total images to inspect...")

    rotated_count = 0
    for img_path in image_files:
        if rotate_left_90(img_path):
            rotated_count += 1

    print(f"\n[COMPLETE] Rotation finished! Rotated {rotated_count} landscape images 90° left to portrait orientation.")


if __name__ == "__main__":
    main()
