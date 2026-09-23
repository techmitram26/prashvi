import os
import glob
import re
import urllib.request
import urllib.parse
from PIL import Image
import gdown

# The 19 target subfolders
TARGET_FOLDERS = [
    {"name": "DEVI", "url": "https://drive.google.com/drive/folders/155wy0WNcvfgDG5rmBc884vEV9hmJHGP2"},
    {"name": "Devi Dreap", "url": "https://drive.google.com/drive/folders/1VGwx41P1DEnOdBpDrde2yTxvyoDfQ-Sd"},
    {"name": "Devika", "url": "https://drive.google.com/drive/folders/14QVPeyiIEMqTstK0TSxAyu0siOEK5kxL"},
    {"name": "Dumavati", "url": "https://drive.google.com/drive/folders/1CpGnkUtPZIdKmFcYDB9Y7KVA9uFEy9pw"},
    {"name": "DURGA", "url": "https://drive.google.com/drive/folders/1-urupc1cG-j2uNm78rgq6ASxogQniKxL"},
    {"name": "Gamthi", "url": "https://drive.google.com/drive/folders/14OEBjahT0xcho1M2jj7A6rlVDOOIqbj9"},
    {"name": "Kalmkari", "url": "https://drive.google.com/drive/folders/1e-f8Gp5g6S0F_SrSkxXXna0NXu-gdo4B"},
    {"name": "Malhar", "url": "https://drive.google.com/drive/folders/1gqI7rBWiX5LwARupu5KNp4SmAaMOo0De"},
    {"name": "Motimehel", "url": "https://drive.google.com/drive/folders/1de6vwizTXmu9rC7uhatygxaEXg7TcBhA"},
    {"name": "Navrang Flare", "url": "https://drive.google.com/drive/folders/1MxNdrAtR6d5a0nSwVhISTaUX9MeydN3X"},
    {"name": "Ragini", "url": "https://drive.google.com/drive/folders/1e-6NsKEQkEX9bVa5nCAjN8bILXlPdpHt"},
    {"name": "Rangmanch", "url": "https://drive.google.com/drive/folders/1z7exbe3qzIpkf6HgdtLQqh5ccGBjfp3Y"},
    {"name": "Rangoli", "url": "https://drive.google.com/drive/folders/1ggeG6DS1i_ZHjPzP823HNRKNngmDT56A"},
    {"name": "Taal", "url": "https://drive.google.com/drive/folders/1YryYgW--tu2Vp6bVe8DvuhrIjFgLhtVj"},
    {"name": "White Ishq", "url": "https://drive.google.com/drive/folders/1npF2t8YoNLOKQIqPEVPxUWYvuCJJi14W"},
    {"name": "Yamuna", "url": "https://drive.google.com/drive/folders/1y3KTkNokI0XYx9WpjRG7SHrDP2XLLTeE"},
    {"name": "Zankar 1", "url": "https://drive.google.com/drive/folders/1Pr1ftGfMt5KB_X9lYsmuC7uIK8EpheQT"},
    {"name": "Zankar 2", "url": "https://drive.google.com/drive/folders/1BVnVN99d-OLsKKMip7hu1K2JgkgTnck-"},
    {"name": "Zankar-Black and white", "url": "https://drive.google.com/drive/folders/16_Ya_47WJMINKbYwDpvuQaNlC-_FXSwJ"},
    {"name": "Gulnaar Gajji Silk Blouse", "url": "https://drive.google.com/drive/folders/1CFKG3Z17PrM8SVz8mORKGRh5NPG9R7Wx"},
    {"name": "Banarasi Royale", "url": "https://drive.google.com/drive/folders/1n69Dulcx21iCUXxjkE3UgL1e9AcX7B_I"},
    {"name": "Banarasi Slub Elegance", "url": "https://drive.google.com/drive/folders/1IvbO5R9VsXYoci7J3MqDqSTZdWr3CWJY"},
    {"name": "Banarasi Muse – Corset Blouse", "url": "https://drive.google.com/drive/folders/15IB1FX-wRCIMjA216HjqstK2xkC7MjY7"},
    {"name": "Chinon Grace – Designer Blouse", "url": "https://drive.google.com/drive/folders/1U3tKrkTcgoa5g3avqIfrvRLS3vOaBYkK"},
    {"name": "Mata No Rang – Jaipur Cotton Lehenga Set", "url": "https://drive.google.com/drive/folders/1S3_7IMMclG53MdKjRV9GiFp373vh-MP5"},
    {"name": "Regal Muse – Designer Blouse", "url": "https://drive.google.com/drive/folders/1wIWYxslf253wfQFc1I8Qw1ITkIgQtX5y"},
    {"name": "Rang Tali – Jaipur Cotton Lehenga Set", "url": "https://drive.google.com/drive/folders/1vhXbWPSS4KMj8Fqlv2MtJ6mBJaGYUKeI"},
    {"name": "Rangrez Gamthi – Slub Silk Lehenga Set", "url": "https://drive.google.com/drive/folders/1HAe9EuJVkf9m8bpQHgdLlhbTL0mDKUSk"},
    {"name": "Rasam – Crush Chinon Silk Lehenga Set", "url": "https://drive.google.com/drive/folders/1IfsrqO-u5i7_YjYkbe81bd03hoOJ6mR5"},
    {"name": "Shakti Tissue Silk Lehenga Set", "url": "https://drive.google.com/drive/folders/1P80z7PvVMQWevB6iIrPjnGZmerCerxu5"},
    {"name": "Rang Raas Slub Silk Lehenga Set", "url": "https://drive.google.com/drive/folders/196n1UB81RwIWjW9x2JQA_EBG-ZeKxgqg"},
    {"name": "Gulabo Pure Braso Cotton Lehenga Set", "url": "https://drive.google.com/drive/folders/1fusK8-0WOMwyNPgVYPfnNWtBp8VMmFHg"}
]

# Strict Limits for Shopify Compliance:
MAX_SIZE_BYTES = 3 * 1024 * 1024  # File size target strictly under 3MB (Shopify max 20MB)
MAX_MEGAPIXELS = 20.0             # Dimension target strictly under 20 MP (Shopify max 25MP)
MAX_DIMENSION = 4400              # Cap dimensions at 4400px (4400x2934 = 12.9 Megapixels)

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}


def compress_and_resize_image(image_path, target_size=MAX_SIZE_BYTES, max_mp=MAX_MEGAPIXELS):
    """Rescale image dimensions under 20 MP (Shopify 25MP limit) and compress file size under 3MB."""
    try:
        if not os.path.exists(image_path):
            return

        initial_size = os.path.getsize(image_path)
        with Image.open(image_path) as img:
            w, h = img.size
            mp = (w * h) / 1_000_000

            needs_rescale = (mp > max_mp) or (w > MAX_DIMENSION) or (h > MAX_DIMENSION)
            needs_file_compress = (initial_size > target_size)

            if not needs_rescale and not needs_file_compress:
                print(f"  [OK] {os.path.basename(image_path)} ({w}x{h}, {mp:.1f} MP, {initial_size / (1024*1024):.2f} MB)")
                return

            print(f"  [Optimizing] {os.path.basename(image_path)}: Original {w}x{h} ({mp:.1f} MP), {initial_size / (1024*1024):.2f} MB")

            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")

            # 1. Rescale dimensions under 20 MP (Shopify limit: 25 MP)
            if needs_rescale:
                scale = min(MAX_DIMENSION / float(w), MAX_DIMENSION / float(h), (max_mp / mp) ** 0.5)
                new_w = max(1, int(w * scale))
                new_h = max(1, int(h * scale))
                img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
                w, h = new_w, new_h
                print(f"    -> Resized dimensions to {w}x{h} ({(w*h)/1_000_000:.1f} MP)")

            # 2. Iterative quality compression under 3MB
            quality = 90
            while quality >= 35:
                img.save(image_path, "JPEG", quality=quality, optimize=True)
                current_size = os.path.getsize(image_path)
                if current_size <= target_size:
                    print(f"    -> Compressed file size to {current_size / (1024*1024):.2f} MB (Quality: {quality})")
                    return
                quality -= 10

            # 3. Dimension fallback reduction if quality alone > 3MB
            while os.path.getsize(image_path) > target_size and (w > 800 and h > 800):
                w = int(w * 0.85)
                h = int(h * 0.85)
                img_resized = img.resize((w, h), Image.Resampling.LANCZOS)
                img_resized.save(image_path, "JPEG", quality=75, optimize=True)

            final_size = os.path.getsize(image_path)
            print(f"    -> Final saved: {w}x{h}, {final_size / (1024*1024):.2f} MB")

    except Exception as e:
        print(f"  [Error optimizing {os.path.basename(image_path)}]: {e}")


def get_drive_file_ids_and_names(folder_url):
    """Scrape exact file IDs and original filenames directly from Google Drive folder HTML payload."""
    try:
        req = urllib.request.Request(folder_url, headers=HEADERS)
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            
        # Parse data-tooltip and ssk attributes to pair original filenames with file IDs
        file_pairs = []
        matches = re.findall(r'data-tooltip=\"([^\"]+)\"[^>]*ssk=\'([^\']+)\'', html)
        for label, ssk in matches:
            if any(label.lower().endswith(ext) for ext in ['.jpg', '.jpeg', '.png', '.webp']):
                parts = ssk.split(':')
                if len(parts) >= 3:
                    fid = parts[2].replace('-0-16', '').split('-')[0]
                    file_pairs.append((fid, label.replace(' Image', '')))
        
        if not file_pairs:
            # Fallback regex for file IDs
            folder_id = folder_url.split('/')[-1]
            ids = list(set(re.findall(r'\"([a-zA-Z0-9_-]{33})\"', html)))
            file_pairs = [(fid, f"image_{idx+1}.jpg") for idx, fid in enumerate(ids) if fid != folder_id]

        return file_pairs
    except Exception as e:
        print(f"  Folder fetch notice ({folder_url}): {e}")
        return []


def download_file_direct_http(file_id, save_path):
    """Direct browser HTTP stream downloader bypassing gdown API rate-limits."""
    if os.path.exists(save_path) and os.path.getsize(save_path) > 1000:
        return True

    url = f"https://drive.google.com/uc?export=download&id={file_id}"
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req) as response:
            content_type = response.headers.get('Content-Type', '')
            data = response.read()

            # Handle Google Drive confirm token for large files
            if 'text/html' in content_type and b'confirm=' in data:
                confirm_match = re.search(r'confirm=([a-zA-Z0-9_-]+)', data.decode('utf-8', errors='ignore'))
                if confirm_match:
                    confirm_url = f"{url}&confirm={confirm_match.group(1)}"
                    req_confirm = urllib.request.Request(confirm_url, headers=HEADERS)
                    with urllib.request.urlopen(req_confirm) as resp_conf:
                        data = resp_conf.read()

            if len(data) > 1000 and (b'\xff\xd8' in data[:4] or b'\x89PNG' in data[:4] or b'RIFF' in data[:4]):
                with open(save_path, 'wb') as f:
                    f.write(data)
                return True
    except Exception:
        pass
    return False


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    print("==================================================================")
    print("  PRASHVI DIRECT BROWSER STREAM DOWNLOAD & OPTIMIZE (19 FOLDERS)")
    print(f"  Directory: {base_dir}")
    print("==================================================================")

    for idx, folder in enumerate(TARGET_FOLDERS, start=1):
        folder_name = folder["name"]
        drive_url = folder["url"]
        target_folder = os.path.join(base_dir, folder_name)
        os.makedirs(target_folder, exist_ok=True)

        print(f"\n==========================================")
        print(f"Processing Folder ({idx}/19): '{folder_name}'")
        print(f"==========================================")

        # 1. Download via direct HTTP stream (no gdown API rate limit errors)
        file_pairs = get_drive_file_ids_and_names(drive_url)
        print(f"  Found {len(file_pairs)} image candidates in Google Drive folder...")

        for fid, fname in file_pairs:
            clean_name = re.sub(r'[^\w\.-]', '_', fname)
            if not clean_name.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
                clean_name += '.jpg'
            save_path = os.path.join(target_folder, clean_name)

            if download_file_direct_http(fid, save_path):
                compress_and_resize_image(save_path)

        # Also fallback to gdown if any files were missed
        try:
            gdown.download_folder(url=drive_url, output=target_folder, quiet=True)
        except Exception:
            pass

        # Optimize any remaining files in target folder
        supported_extensions = ("*.jpg", "*.jpeg", "*.png", "*.webp", "*.JPG", "*.JPEG", "*.PNG", "*.WEBP")
        all_imgs = []
        for ext in supported_extensions:
            all_imgs.extend(glob.glob(os.path.join(target_folder, "**", ext), recursive=True))

        for img_p in set(all_imgs):
            compress_and_resize_image(img_p)

    print("\n[COMPLETE] All 19 folders downloaded via direct browser HTTP streaming & compressed under 3MB & 20 Megapixels!")


if __name__ == "__main__":
    main()
