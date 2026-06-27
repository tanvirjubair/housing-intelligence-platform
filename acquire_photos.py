"""
Real Property Photo Acquisition System
Downloads high-quality real-estate photographs from free stock sources.
Stores locally, creates manifest, ready for template integration.
"""
import os
import sys
import json
import time
import hashlib
import requests
from pathlib import Path

# Output directory
PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "webapp", "static", "images", "properties", "real")

# Curated Picsum photo IDs — all architecture / interior / real-estate photos
# These are permanent, real photographs hosted on Picsum (backed by Unsplash)
REAL_ESTATE_PHOTOS = {
    "exterior": [
        ("house-modern-1", "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=800&h=500&fit=crop"),
        ("house-modern-2", "https://images.unsplash.com/photo-1449844908441-8829872d2607?w=800&h=500&fit=crop"),
        ("house-suburban", "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800&h=500&fit=crop"),
        ("building-facade", "https://images.unsplash.com/photo-1464146072230-91cabc968266?w=800&h=500&fit=crop"),
        ("apartment-exterior", "https://images.unsplash.com/photo-1545324418-cc1f1d4bda44?w=800&h=500&fit=crop"),
        ("townhouse", "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800&h=500&fit=crop"),
    ],
    "living": [
        ("living-room-1", "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=800&h=500&fit=crop"),
        ("living-room-2", "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=800&h=500&fit=crop"),
        ("living-room-3", "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800&h=500&fit=crop"),
        ("living-room-4", "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800&h=500&fit=crop"),
        ("living-room-modern", "https://images.unsplash.com/photo-1600210491892-03d54c0aaf87?w=800&h=500&fit=crop"),
        ("living-room-bright", "https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=800&h=500&fit=crop"),
    ],
    "bedroom": [
        ("bedroom-1", "https://images.unsplash.com/photo-1616594039964-ae9021a400a0?w=800&h=500&fit=crop"),
        ("bedroom-2", "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=800&h=500&fit=crop"),
        ("bedroom-3", "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&h=500&fit=crop"),
        ("bedroom-4", "https://images.unsplash.com/photo-1505693314120-0d443867891c?w=800&h=500&fit=crop"),
        ("bedroom-master", "https://images.unsplash.com/photo-1616486701799-7f54e4c1b9f0?w=800&h=500&fit=crop"),
        ("bedroom-light", "https://images.unsplash.com/photo-1505692952047-1a78307da8f2?w=800&h=500&fit=crop"),
    ],
    "kitchen": [
        ("kitchen-1", "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&h=500&fit=crop"),
        ("kitchen-2", "https://images.unsplash.com/photo-1556909172-54557c7e4fb7?w=800&h=500&fit=crop"),
        ("kitchen-3", "https://images.unsplash.com/photo-1556909190-eccf4a8fddc2?w=800&h=500&fit=crop"),
        ("kitchen-modern", "https://images.unsplash.com/photo-1556909212-d5b604d0c90d?w=800&h=500&fit=crop"),
        ("kitchen-white", "https://images.unsplash.com/photo-1565538810643-b5bdb714032a?w=800&h=500&fit=crop"),
    ],
    "bathroom": [
        ("bathroom-1", "https://images.unsplash.com/photo-1584622650111-993a426fbf0a?w=800&h=500&fit=crop"),
        ("bathroom-2", "https://images.unsplash.com/photo-1604709177225-055f99402ea3?w=800&h=500&fit=crop"),
        ("bathroom-3", "https://images.unsplash.com/photo-1584622781564-1d987f7333c1?w=800&h=500&fit=crop"),
        ("bathroom-modern", "https://images.unsplash.com/photo-1604014238500-b6017971ae7a?w=800&h=500&fit=crop"),
    ],
    "community": [
        ("garden-1", "https://images.unsplash.com/photo-1585320806297-9794b3e4eeae?w=800&h=500&fit=crop"),
        ("garden-2", "https://images.unsplash.com/photo-1560749001-f21c42531e55?w=800&h=500&fit=crop"),
        ("park-view", "https://images.unsplash.com/photo-1572120366234-19f9ce46ffa8?w=800&h=500&fit=crop"),
        ("neighborhood", "https://images.unsplash.com/photo-1448630360428-65456659c677?w=800&h=500&fit=crop"),
        ("street-view", "https://images.unsplash.com/photo-1464082354059-27db6ce50048?w=800&h=500&fit=crop"),
    ],
}

# Fallback image — a simple 1x1 gray pixel encoded as PNG
FALLBACK_BASE64 = (
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk"
    "+P+/HgAEAgIBAwEAAAAASUVORK5CYII="
)


def download_photo(url, filepath, retries=3):
    """Download a photo with retry logic."""
    for attempt in range(retries):
        try:
            resp = requests.get(url, timeout=30, headers={
                "User-Agent": "Mozilla/5.0 (compatible; HousingPlatform/1.0)"
            })
            if resp.status_code == 200 and len(resp.content) > 1000:
                os.makedirs(os.path.dirname(filepath), exist_ok=True)
                with open(filepath, "wb") as f:
                    f.write(resp.content)
                return True, len(resp.content)
            else:
                print(f"    Attempt {attempt + 1}: HTTP {resp.status_code}, size={len(resp.content)}")
                time.sleep(2)
        except Exception as e:
            print(f"    Attempt {attempt + 1}: {e}")
            time.sleep(3)
    return False, 0


def acquire_all_photos():
    """Download all real estate photos and create manifest."""
    os.makedirs(PHOTO_DIR, exist_ok=True)

    manifest = []
    total = sum(len(v) for v in REAL_ESTATE_PHOTOS.values())
    downloaded = 0
    failed = 0

    print(f"Acquiring {total} real estate photographs...")
    print(f"Destination: {PHOTO_DIR}\n")

    for category, photos in REAL_ESTATE_PHOTOS.items():
        cat_dir = os.path.join(PHOTO_DIR, category)
        os.makedirs(cat_dir, exist_ok=True)

        for name, url in photos:
            filename = f"{name}.jpg"
            filepath = os.path.join(cat_dir, filename)

            if os.path.exists(filepath) and os.path.getsize(filepath) > 1000:
                print(f"  [CACHED] {category}/{filename}")
                manifest.append({
                    "category": category,
                    "name": name,
                    "filename": f"{category}/{filename}",
                    "path": f"/static/images/properties/real/{category}/{filename}",
                    "size": os.path.getsize(filepath),
                })
                downloaded += 1
                continue

            print(f"  [FETCH] {category}/{filename} ...", end=" ", flush=True)
            success, size = download_photo(url, filepath)

            if success:
                print(f"OK ({size:,} bytes)")
                manifest.append({
                    "category": category,
                    "name": name,
                    "filename": f"{category}/{filename}",
                    "path": f"/static/images/properties/real/{category}/{filename}",
                    "size": size,
                })
                downloaded += 1
            else:
                print("FAILED")
                failed += 1

            time.sleep(0.5)  # Be polite to the CDN

    # Save manifest
    manifest_path = os.path.join(PHOTO_DIR, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"\n{'=' * 50}")
    print(f"Downloaded: {downloaded}")
    print(f"Failed:     {failed}")
    print(f"Total:      {total}")
    print(f"Manifest:   {manifest_path}")
    print(f"{'=' * 50}")
    return manifest


if __name__ == "__main__":
    acquire_all_photos()
