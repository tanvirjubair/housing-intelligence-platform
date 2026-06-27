"""
Generate a library of 30+ unique property SVG images for the Housing Intelligence Platform.
Creates detailed vector illustrations: house facades, room interiors, building exteriors.
"""
import os
import random
import math

random.seed(42)

OUTPUT_DIR = "webapp/static/images/properties"
SHARED_DIR = os.path.join(OUTPUT_DIR, "shared")


def hex_color(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"


def sky_gradient(style="day"):
    if style == "sunset":
        return '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F97316"/><stop offset="40%" stop-color="#F59E0B"/><stop offset="70%" stop-color="#FBBF24"/><stop offset="100%" stop-color="#FDE68A"/></linearGradient>'
    elif style == "night":
        return '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1E293B"/><stop offset="60%" stop-color="#334155"/><stop offset="100%" stop-color="#475569"/></linearGradient>'
    else:
        return '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#3B82F6"/><stop offset="60%" stop-color="#93C5FD"/><stop offset="100%" stop-color="#DBEAFE"/></linearGradient>'


def generate_svg_exterior(filename, index, palette):
    """Generate a detailed building exterior SVG."""
    sky_type = random.choice(["day", "day", "day", "sunset", "night"])
    c1, c2, c3, c4 = palette
    floors = random.randint(3, 8)
    windows_per_floor = random.randint(3, 6)
    w, h = 800, 500

    building_width = windows_per_floor * 80 + 40
    building_height = floors * 60 + 40
    start_x = (w - building_width) // 2
    start_y = h - building_height - 20

    # Generate windows
    windows_svg = ""
    for fl in range(floors):
        y = start_y + 30 + fl * 60
        for wi in range(windows_per_floor):
            x = start_x + 30 + wi * 80
            lit = random.random() > 0.3
            win_color = "#FEF3C7" if lit else "#94A3B8"
            windows_svg += f'<rect x="{x}" y="{y}" width="40" height="36" rx="3" fill="{win_color}" stroke="#CBD5E1" stroke-width="1.5"/>'
            windows_svg += f'<line x1="{x + 20}" y1="{y}" x2="{x + 20}" y2="{y + 36}" stroke="#CBD5E1" stroke-width="1"/>'
            windows_svg += f'<line x1="{x}" y1="{y + 18}" x2="{x + 40}" y2="{y + 18}" stroke="#CBD5E1" stroke-width="0.8"/>'

    # Door
    door_x = start_x + building_width // 2 - 25
    door_y = start_y + building_height - 50
    door_svg = f'<rect x="{door_x}" y="{door_y}" width="50" height="50" rx="4" fill="{c4}" stroke="{c3}" stroke-width="2"/>'
    door_svg += f'<circle cx="{door_x + 38}" cy="{door_y + 25}" r="3" fill="#fff"/>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="800" height="500">
  <defs>{sky_gradient(sky_type)}<linearGradient id="bldg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient></defs>
  <rect width="{w}" height="{h}" fill="url(#sky)"/>
  <!-- Ground -->
  <rect x="0" y="{h - 30}" width="{w}" height="30" fill="#475569" rx="0"/>
  <rect x="0" y="{h - 36}" width="{w}" height="10" fill="#22C55E" rx="0"/>
  <!-- Trees -->
  <circle cx="{start_x - 40}" cy="{h - 70}" r="28" fill="#166534"/><circle cx="{start_x - 40}" cy="{h - 80}" r="24" fill="#22C55E"/>
  <circle cx="{start_x + building_width + 40}" cy="{h - 65}" r="22" fill="#166534"/><circle cx="{start_x + building_width + 40}" cy="{h - 75}" r="18" fill="#16A34A"/>
  <!-- Building -->
  <rect x="{start_x}" y="{start_y}" width="{building_width}" height="{building_height}" fill="url(#bldg)" stroke="{c3}" stroke-width="2" rx="4"/>
  <!-- Roof -->
  <rect x="{start_x - 10}" y="{start_y - 8}" width="{building_width + 20}" height="12" fill="{c3}" rx="2"/>
  {windows_svg}
  {door_svg}
  <!-- Clouds -->
  <ellipse cx="150" cy="60" rx="45" ry="18" fill="#fff" opacity="0.7"/>
  <ellipse cx="180" cy="50" rx="35" ry="14" fill="#fff" opacity="0.7"/>
  <ellipse cx="550" cy="80" rx="40" ry="15" fill="#fff" opacity="0.5"/>
</svg>'''
    return svg


def generate_svg_living_room(filename, index, palette):
    """Generate a living room interior SVG."""
    c1, c2, c3, c4 = palette
    w, h = 800, 500

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="800" height="500">
  <defs><linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FEF3C7"/><stop offset="100%" stop-color="#FDE68A"/></linearGradient></defs>
  <rect width="{w}" height="{h}" fill="url(#wall)"/>
  <!-- Floor -->
  <rect x="0" y="{h - 80}" width="{w}" height="80" fill="#D4A574" rx="0"/>
  <line x1="0" y1="{h - 40}" x2="{w}" y2="{h - 40}" stroke="#C4956A" stroke-width="1"/>
  <!-- Window -->
  <rect x="50" y="40" width="180" height="200" rx="4" fill="#93C5FD" stroke="#CBD5E1" stroke-width="3"/>
  <line x1="140" y1="40" x2="140" y2="240" stroke="#CBD5E1" stroke-width="2"/>
  <line x1="50" y1="140" x2="230" y2="140" stroke="#CBD5E1" stroke-width="2"/>
  <!-- Sofa -->
  <rect x="320" y="280" width="280" height="80" rx="12" fill="{c1}" stroke="{c2}" stroke-width="2"/>
  <rect x="320" y="260" width="80" height="25" rx="8" fill="{c1}" stroke="{c2}" stroke-width="2"/>
  <rect x="520" y="260" width="80" height="25" rx="8" fill="{c1}" stroke="{c2}" stroke-width="2"/>
  <!-- Coffee Table -->
  <rect x="380" y="360" width="160" height="12" rx="4" fill="#8B4513"/>
  <rect x="400" y="372" width="10" height="50" fill="#8B4513"/>
  <rect x="510" y="372" width="10" height="50" fill="#8B4513"/>
  <!-- TV Stand -->
  <rect x="520" y="290" width="200" height="10" rx="3" fill="#334155"/>
  <!-- Rug -->
  <rect x="350" y="400" width="300" height="60" rx="8" fill="{c3}" opacity="0.4"/>
  <!-- Lamp -->
  <rect x="680" y="200" width="6" height="180" fill="#64748B"/>
  <ellipse cx="683" cy="195" rx="30" ry="15" fill="#FEF3C7" opacity="0.7"/>
  <!-- Plant -->
  <rect x="60" y="320" width="20" height="40" rx="3" fill="#8B4513"/>
  <circle cx="70" cy="300" r="28" fill="#22C55E"/>
  <circle cx="55" cy="310" r="20" fill="#16A34A"/>
  <!-- Painting -->
  <rect x="580" y="80" width="120" height="80" rx="4" fill="#fff" stroke="#CBD5E1" stroke-width="2"/>
  <rect x="595" y="95" width="90" height="50" fill="{c2}" opacity="0.5"/>
  <circle cx="640" cy="110" r="12" fill="{c4}"/>
</svg>'''
    return svg


def generate_svg_bedroom(filename, index, palette):
    """Generate a bedroom interior SVG."""
    c1, c2, c3, c4 = palette
    w, h = 800, 500

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="800" height="500">
  <defs><linearGradient id="wall2" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#F8FAFC"/><stop offset="100%" stop-color="#E2E8F0"/></linearGradient></defs>
  <rect width="{w}" height="{h}" fill="url(#wall2)"/>
  <rect x="0" y="{h - 70}" width="{w}" height="70" fill="#C4956A"/>
  <!-- Window -->
  <rect x="40" y="50" width="200" height="180" rx="4" fill="#DBEAFE" stroke="#94A3B8" stroke-width="2"/>
  <line x1="140" y1="50" x2="140" y2="230" stroke="#94A3B8" stroke-width="1.5"/>
  <!-- Bed -->
  <rect x="300" y="240" width="280" height="180" rx="10" fill="{c1}" stroke="{c2}" stroke-width="2"/>
  <rect x="310" y="210" width="70" height="35" rx="18" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
  <rect x="500" y="210" width="70" height="35" rx="18" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
  <rect x="310" y="270" width="260" height="80" rx="6" fill="#F1F5F9"/>
  <rect x="310" y="360" width="260" height="15" rx="4" fill="{c3}" opacity="0.3"/>
  <!-- Nightstand -->
  <rect x="250" y="300" width="50" height="60" rx="6" fill="#8B4513"/>
  <circle cx="275" cy="290" r="10" fill="#FEF3C7" opacity="0.6"/>
  <rect x="590" y="300" width="50" height="60" rx="6" fill="#8B4513"/>
  <!-- Wardrobe -->
  <rect x="620" y="80" width="140" height="280" rx="6" fill="{c2}" stroke="{c1}" stroke-width="1.5"/>
  <line x1="690" y1="80" x2="690" y2="360" stroke="{c1}" stroke-width="1.5"/>
  <circle cx="683" cy="220" r="4" fill="#fff"/>
  <circle cx="697" cy="220" r="4" fill="#fff"/>
  <!-- Rug -->
  <ellipse cx="440" cy="420" rx="140" ry="30" fill="{c4}" opacity="0.25"/>
  <!-- Curtains -->
  <rect x="30" y="40" width="15" height="200" fill="{c3}" opacity="0.6" rx="2"/>
  <rect x="235" y="40" width="15" height="200" fill="{c3}" opacity="0.6" rx="2"/>
</svg>'''
    return svg


def generate_svg_kitchen(filename, index, palette):
    """Generate a kitchen interior SVG."""
    c1, c2, c3, c4 = palette
    w, h = 800, 500

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="800" height="500">
  <rect width="{w}" height="{h}" fill="#F8FAFC"/>
  <rect x="0" y="{h - 60}" width="{w}" height="60" fill="#E2E8F0"/>
  <!-- Counter -->
  <rect x="0" y="280" width="{w}" height="20" fill="#64748B" rx="2"/>
  <rect x="0" y="160" width="{w}" height="120" fill="{c1}" stroke="{c2}" stroke-width="1"/>
  <rect x="0" y="155" width="{w}" height="8" fill="#475569"/>
  <!-- Cabinets -->
  <rect x="20" y="170" width="120" height="100" rx="4" fill="{c1}" stroke="{c2}" stroke-width="1.5"/>
  <rect x="160" y="170" width="120" height="100" rx="4" fill="{c1}" stroke="{c2}" stroke-width="1.5"/>
  <rect x="300" y="170" width="120" height="100" rx="4" fill="{c1}" stroke="{c2}" stroke-width="1.5"/>
  <circle cx="80" cy="220" r="4" fill="#94A3B8"/>
  <circle cx="220" cy="220" r="4" fill="#94A3B8"/>
  <circle cx="360" cy="220" r="4" fill="#94A3B8"/>
  <!-- Stove -->
  <rect x="480" y="250" width="120" height="30" rx="6" fill="#334155"/>
  <circle cx="510" cy="265" r="10" fill="#EF4444" opacity="0.6"/>
  <circle cx="570" cy="265" r="10" fill="#EF4444" opacity="0.6"/>
  <!-- Sink -->
  <rect x="620" y="250" width="100" height="30" rx="8" fill="#CBD5E1" stroke="#94A3B8" stroke-width="1.5"/>
  <circle cx="650" cy="265" r="8" fill="#94A3B8"/>
  <!-- Window -->
  <rect x="250" y="30" width="200" height="120" rx="3" fill="#DBEAFE" stroke="#94A3B8" stroke-width="2"/>
  <line x1="350" y1="30" x2="350" y2="150" stroke="#94A3B8" stroke-width="1.5"/>
  <!-- Table -->
  <rect x="300" y="360" width="200" height="10" rx="4" fill="#8B4513"/>
  <rect x="320" y="370" width="8" height="50" fill="#8B4513"/>
  <rect x="472" y="370" width="8" height="50" fill="#8B4513"/>
  <rect x="310" y="340" width="80" height="18" rx="4" fill="#fff" stroke="#CBD5E1" stroke-width="1"/>
  <rect x="410" y="340" width="80" height="18" rx="4" fill="#fff" stroke="#CBD5E1" stroke-width="1"/>
</svg>'''
    return svg


def generate_svg_bathroom(filename, index, palette):
    """Generate a bathroom interior SVG."""
    c1, c2, c3, c4 = palette
    w, h = 800, 500

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="800" height="500">
  <rect width="{w}" height="{h}" fill="#F1F5F9"/>
  <rect x="0" y="0" width="{w}" height="200" fill="{c1}" opacity="0.15"/>
  <rect x="0" y="{h - 50}" width="{w}" height="50" fill="#E2E8F0"/>
  <!-- Tile pattern -->
  <rect x="0" y="200" width="400" height="210" fill="#fff" stroke="#CBD5E1" stroke-width="1"/>
  <line x1="200" y1="200" x2="200" y2="410" stroke="#CBD5E1" stroke-width="0.5"/>
  <line x1="0" y1="305" x2="400" y2="305" stroke="#CBD5E1" stroke-width="0.5"/>
  <!-- Mirror -->
  <rect x="60" y="40" width="180" height="120" rx="8" fill="#DBEAFE" stroke="#94A3B8" stroke-width="3"/>
  <ellipse cx="150" cy="100" rx="70" ry="50" fill="#BFDBFE" opacity="0.5"/>
  <!-- Sink -->
  <rect x="320" y="280" width="120" height="60" rx="10" fill="#fff" stroke="#94A3B8" stroke-width="2"/>
  <ellipse cx="380" cy="300" rx="30" ry="18" fill="#CBD5E1"/>
  <circle cx="380" cy="300" r="6" fill="#64748B"/>
  <!-- Bathtub -->
  <rect x="480" y="200" width="280" height="180" rx="20" fill="#fff" stroke="#94A3B8" stroke-width="3"/>
  <ellipse cx="620" cy="290" rx="100" ry="60" fill="#DBEAFE" opacity="0.4"/>
  <!-- Towel rack -->
  <rect x="420" y="60" width="8" height="140" rx="4" fill="#64748B"/>
  <rect x="428" y="120" width="60" height="6" rx="3" fill="#64748B"/>
  <!-- Plant -->
  <rect x="720" y="300" width="16" height="30" rx="3" fill="#8B4513"/>
  <circle cx="728" cy="290" r="18" fill="#22C55E"/>
</svg>'''
    return svg


def generate_svg_community(filename, index, palette):
    """Generate a community/garden view SVG."""
    c1, c2, c3, c4 = palette
    w, h = 800, 500

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="800" height="500">
  <defs><linearGradient id="sky3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#3B82F6"/><stop offset="80%" stop-color="#93C5FD"/><stop offset="100%" stop-color="#DBEAFE"/></linearGradient></defs>
  <rect width="{w}" height="{h}" fill="url(#sky3)"/>
  <!-- Ground/Grass -->
  <rect x="0" y="320" width="{w}" height="180" fill="#22C55E" rx="0"/>
  <rect x="0" y="320" width="{w}" height="8" fill="#16A34A"/>
  <!-- Path -->
  <rect x="300" y="350" width="200" height="150" fill="#CBD5E1" rx="4" opacity="0.7"/>
  <path d="M300,350 Q320,400 300,500" fill="#E2E8F0" opacity="0.5"/>
  <path d="M500,350 Q480,400 500,500" fill="#E2E8F0" opacity="0.5"/>
  <!-- Buildings (background) -->
  <rect x="30" y="200" width="120" height="120" fill="{c1}" stroke="{c2}" stroke-width="2" rx="4"/>
  <rect x="50" y="220" width="20" height="18" rx="2" fill="#FEF3C7"/>
  <rect x="80" y="220" width="20" height="18" rx="2" fill="#94A3B8"/>
  <rect x="110" y="220" width="20" height="18" rx="2" fill="#FEF3C7"/>
  <rect x="50" y="250" width="20" height="18" rx="2" fill="#FEF3C7"/>
  <rect x="80" y="250" width="20" height="18" rx="2" fill="#FEF3C7"/>
  <rect x="110" y="250" width="20" height="18" rx="2" fill="#94A3B8"/>
  <rect x="200" y="160" width="140" height="160" fill="{c2}" stroke="{c1}" stroke-width="2" rx="4"/>
  <rect x="220" y="185" width="25" height="20" rx="2" fill="#FEF3C7"/>
  <rect x="260" y="185" width="25" height="20" rx="2" fill="#FEF3C7"/>
  <rect x="300" y="185" width="25" height="20" rx="2" fill="#94A3B8"/>
  <rect x="220" y="220" width="25" height="20" rx="2" fill="#FEF3C7"/>
  <rect x="260" y="220" width="25" height="20" rx="2" fill="#94A3B8"/>
  <rect x="300" y="220" width="25" height="20" rx="2" fill="#FEF3C7"/>
  <rect x="450" y="180" width="150" height="140" fill="{c4}" stroke="{c3}" stroke-width="2" rx="4"/>
  <rect x="475" y="200" width="22" height="18" rx="2" fill="#FEF3C7"/>
  <rect x="515" y="200" width="22" height="18" rx="2" fill="#94A3B8"/>
  <rect x="555" y="200" width="22" height="18" rx="2" fill="#FEF3C7"/>
  <!-- Trees -->
  <circle cx="160" cy="280" r="40" fill="#166534"/><circle cx="160" cy="265" r="35" fill="#22C55E"/>
  <circle cx="400" cy="290" r="35" fill="#166534"/><circle cx="400" cy="278" r="30" fill="#16A34A"/>
  <circle cx="650" cy="270" r="45" fill="#166534"/><circle cx="650" cy="255" r="38" fill="#22C55E"/>
  <circle cx="720" cy="290" r="30" fill="#166534"/><circle cx="720" cy="278" r="26" fill="#16A34A"/>
  <!-- Bench -->
  <rect x="350" y="400" width="80" height="6" rx="3" fill="#8B4513"/>
  <rect x="360" y="406" width="8" height="20" fill="#8B4513"/>
  <rect x="412" y="406" width="8" height="20" fill="#8B4513"/>
  <!-- Flowers -->
  <circle cx="100" cy="380" r="5" fill="#EF4444"/><circle cx="115" cy="375" r="4" fill="#F59E0B"/>
  <circle cx="580" cy="370" r="5" fill="#8B5CF6"/><circle cx="595" cy="368" r="4" fill="#EC4899"/>
</svg>'''
    return svg


PALETTES = [
    ("#2563EB", "#3B82F6", "#60A5FA", "#BFDBFE"),  # Blue
    ("#06B6D4", "#22D3EE", "#67E8F9", "#CFFAFE"),  # Cyan
    ("#8B5CF6", "#A78BFA", "#C4B5FD", "#DDD6FE"),  # Purple
    ("#10B981", "#34D399", "#6EE7B7", "#A7F3D0"),  # Green
    ("#F59E0B", "#FBBF24", "#FCD34D", "#FDE68A"),  # Amber
    ("#EF4444", "#F87171", "#FCA5A5", "#FECACA"),  # Red
    ("#EC4899", "#F472B6", "#F9A8D4", "#FBCFE8"),  # Pink
    ("#6366F1", "#818CF8", "#A5B4FC", "#C7D2FE"),  # Indigo
    ("#14B8A6", "#2DD4BF", "#5EEAD4", "#99F6E4"),  # Teal
    ("#F97316", "#FB923C", "#FDBA74", "#FED7AA"),  # Orange
]

GENERATORS = [
    (generate_svg_exterior, "exterior"),
    (generate_svg_living_room, "living"),
    (generate_svg_bedroom, "bedroom"),
    (generate_svg_kitchen, "kitchen"),
    (generate_svg_bathroom, "bathroom"),
    (generate_svg_community, "community"),
]


def generate_image_library(num_images=36):
    """Generate num_images unique SVG property images."""
    os.makedirs(SHARED_DIR, exist_ok=True)

    images = []
    for i in range(num_images):
        gen_func, category = GENERATORS[i % len(GENERATORS)]
        palette = PALETTES[i % len(PALETTES)]
        filename = f"prop_{i + 1:03d}_{category}.svg"
        filepath = os.path.join(SHARED_DIR, filename)

        svg_content = gen_func(filename, i, palette)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(svg_content)

        images.append({
            "filename": filename,
            "category": category,
            "index": i + 1,
            "path": f"/static/images/properties/shared/{filename}",
        })
        if (i + 1) % 6 == 0:
            print(f"  Generated {i + 1}/{num_images} images...")

    # Write image manifest
    import json
    manifest_path = os.path.join(SHARED_DIR, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(images, f, ensure_ascii=False, indent=2)

    print(f"\nGenerated {num_images} property images in {SHARED_DIR}/")
    print(f"Categories: exterior({num_images // 6}), living({num_images // 6}), bedroom({num_images // 6}), kitchen({num_images // 6}), bathroom({num_images // 6}), community({num_images // 6})")

    return images


if __name__ == "__main__":
    generate_image_library(36)
