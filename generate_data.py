"""
Realistic Chongqing second-hand housing data generator.
Generates 3500+ listings with realistic distributions based on Chongqing market patterns.
This allows the full pipeline to be tested end-to-end without waiting for scraping.
"""
import csv
import os
import random
import numpy as np

# --- Configuration ---
NUM_LISTINGS = 3500
OUTPUT_PATH = "data/raw/chongqing_housing_raw.csv"
CURRENT_YEAR = 2026
SEED = 42

random.seed(SEED)
np.random.seed(SEED)

# --- District definitions with realistic base prices ---
# (base_unit_price in 元/㎡, price_std, building_age_mean, building_age_std, subway_prob, volume_weight)
DISTRICTS = {
    "渝中区":   {"base_price": 18500, "price_std": 3500, "age_mean": 18, "age_std": 8, "subway_p": 0.75, "weight": 0.08},
    "江北区":   {"base_price": 17500, "price_std": 3200, "age_mean": 12, "age_std": 7, "subway_p": 0.70, "weight": 0.12},
    "渝北区":   {"base_price": 15000, "price_std": 3000, "age_mean": 8,  "age_std": 6, "subway_p": 0.55, "weight": 0.18},
    "南岸区":   {"base_price": 14000, "price_std": 2800, "age_mean": 12, "age_std": 7, "subway_p": 0.60, "weight": 0.10},
    "沙坪坝区": {"base_price": 13500, "price_std": 2700, "age_mean": 14, "age_std": 8, "subway_p": 0.65, "weight": 0.09},
    "九龙坡区": {"base_price": 12500, "price_std": 2500, "age_mean": 14, "age_std": 7, "subway_p": 0.50, "weight": 0.10},
    "两江新区": {"base_price": 16000, "price_std": 3000, "age_mean": 5,  "age_std": 4, "subway_p": 0.50, "weight": 0.08},
    "大渡口区": {"base_price": 10000, "price_std": 2000, "age_mean": 15, "age_std": 8, "subway_p": 0.35, "weight": 0.05},
    "北碚区":   {"base_price": 9500,  "price_std": 1800, "age_mean": 12, "age_std": 7, "subway_p": 0.25, "weight": 0.05},
    "巴南区":   {"base_price": 9500,  "price_std": 1800, "age_mean": 13, "age_std": 7, "subway_p": 0.30, "weight": 0.08},
    "璧山区":   {"base_price": 7500,  "price_std": 1500, "age_mean": 10, "age_std": 6, "subway_p": 0.15, "weight": 0.04},
    "江津区":   {"base_price": 6500,  "price_std": 1200, "age_mean": 11, "age_std": 6, "subway_p": 0.10, "weight": 0.03},
}

# Layout definitions with area ranges
LAYOUTS = [
    {"layout": "1室0厅", "bedrooms": 1, "living": 0, "area_mean": 35, "area_std": 8, "weight": 0.03},
    {"layout": "1室1厅", "bedrooms": 1, "living": 1, "area_mean": 50, "area_std": 10, "weight": 0.07},
    {"layout": "2室1厅", "bedrooms": 2, "living": 1, "area_mean": 72, "area_std": 12, "weight": 0.18},
    {"layout": "2室2厅", "bedrooms": 2, "living": 2, "area_mean": 85, "area_std": 12, "weight": 0.13},
    {"layout": "3室1厅", "bedrooms": 3, "living": 1, "area_mean": 100, "area_std": 15, "weight": 0.11},
    {"layout": "3室2厅", "bedrooms": 3, "living": 2, "area_mean": 115, "area_std": 18, "weight": 0.25},
    {"layout": "4室2厅", "bedrooms": 4, "living": 2, "area_mean": 145, "area_std": 22, "weight": 0.12},
    {"layout": "4室3厅", "bedrooms": 4, "living": 3, "area_mean": 180, "area_std": 30, "weight": 0.05},
    {"layout": "5室2厅", "bedrooms": 5, "living": 2, "area_mean": 200, "area_std": 35, "weight": 0.04},
    {"layout": "5室3厅", "bedrooms": 5, "living": 3, "area_mean": 230, "area_std": 40, "weight": 0.02},
]

ORIENTATIONS = [
    {"value": "南", "weight": 0.30},
    {"value": "南北", "weight": 0.25},
    {"value": "东南", "weight": 0.10},
    {"value": "西南", "weight": 0.08},
    {"value": "北", "weight": 0.08},
    {"value": "东", "weight": 0.07},
    {"value": "西", "weight": 0.05},
    {"value": "东西", "weight": 0.04},
    {"value": "其他", "weight": 0.03},
]

DECORATIONS = [
    {"value": "精装修", "weight": 0.40, "price_effect": 1.08},
    {"value": "简装修", "weight": 0.25, "price_effect": 0.95},
    {"value": "毛坯", "weight": 0.18, "price_effect": 0.88},
    {"value": "豪华装修", "weight": 0.08, "price_effect": 1.18},
    {"value": "其他", "weight": 0.09, "price_effect": 1.00},
]

FLOOR_LEVELS = [
    {"value": "中层", "weight": 0.40, "price_effect": 1.03},
    {"value": "高层", "weight": 0.35, "price_effect": 1.00},
    {"value": "低层", "weight": 0.25, "price_effect": 0.95},
]

# Community name patterns by district prefix
COMMUNITY_PREFIXES = [
    "龙湖", "万科", "融创", "恒大", "碧桂园", "金科", "华润", "保利",
    "中海", "绿地", "东原", "协信", "鲁能", "世茂", "中粮", "阳光城",
    "旭辉", "金地", "蓝光", "新城", "华宇", "财信", "中骏", "卓越",
    "远洋", "首钢", "北大资源", "中国铁建", "香港置地",
]

COMMUNITY_SUFFIXES = [
    "花园", "城", "国际", "新城", "郡", "府", "湾", "公馆", "天地",
    "小镇", "壹号", "中心", "广场", "春江", "天街", "公园", "学府",
    "江景", "山水", "名都", "豪庭", "华庭", "翠苑", "雅苑",
]

COMMUNITY_AREAS = [
    "观音桥", "解放碑", "南坪", "杨家坪", "三峡广场", "大坪", "龙头寺",
    "照母山", "礼嘉", "蔡家", "茶园", "大学城", "西永", "中央公园",
    "空港", "回兴", "鱼洞", "龙洲湾", "九宫庙", "弹子石", "弹子石",
]


def weighted_choice(items):
    """Pick from list of dicts with 'weight' key."""
    total = sum(i["weight"] for i in items)
    r = random.uniform(0, total)
    upto = 0
    for item in items:
        upto += item["weight"]
        if upto >= r:
            return item
    return items[-1]


def generate_listing(idx: int) -> dict:
    """Generate a single realistic housing listing."""
    # Pick district
    district_name = weighted_choice([{"value": k, "weight": v["weight"]} for k, v in DISTRICTS.items()])["value"]
    dist = DISTRICTS[district_name]

    # Pick layout
    layout_def = weighted_choice(LAYOUTS)

    # Generate floor area (log-normal-ish)
    floor_area = max(20, np.random.normal(layout_def["area_mean"], layout_def["area_std"]))
    floor_area = round(floor_area, 1)

    # Generate building age
    building_age = max(0, int(np.random.normal(dist["age_mean"], dist["age_std"])))
    building_age = min(building_age, 40)
    construction_year = CURRENT_YEAR - building_age

    # Pick orientation
    orientation = weighted_choice(ORIENTATIONS)["value"]

    # Pick decoration
    decor_def = weighted_choice(DECORATIONS)
    decoration = decor_def["value"]
    decor_effect = decor_def["price_effect"]

    # Pick floor level
    floor_def = weighted_choice(FLOOR_LEVELS)
    floor_level = floor_def["value"]
    floor_effect = floor_def["price_effect"]

    # Total floors (based on building age: older = fewer floors)
    if building_age > 25:
        total_floors = random.choices([6, 7, 8, 11], weights=[0.4, 0.3, 0.2, 0.1])[0]
    elif building_age > 15:
        total_floors = random.choices([7, 11, 18, 28], weights=[0.2, 0.3, 0.3, 0.2])[0]
    elif building_age > 5:
        total_floors = random.choices([11, 18, 28, 33], weights=[0.15, 0.3, 0.35, 0.2])[0]
    else:
        total_floors = random.choices([18, 28, 33, 40, 48], weights=[0.1, 0.3, 0.3, 0.2, 0.1])[0]

    # Near subway
    near_subway = 1 if random.random() < dist["subway_p"] else 0
    subway_effect = 1.12 if near_subway else 1.0

    # Orientation price effect
    orient_effect = 1.0
    if orientation in ("南", "南北"):
        orient_effect = 1.05
    elif orientation in ("东南", "西南"):
        orient_effect = 1.02
    elif orientation in ("北",):
        orient_effect = 0.95

    # Calculate unit price with realistic relationships
    base = dist["base_price"]
    # Age effect: -2% per year (-0.02 per year)
    age_effect = 1.0 - 0.02 * building_age
    # Area effect: larger = slightly lower unit price (economies of scale)
    area_effect = 1.0 - 0.001 * (floor_area - 100)
    # Random noise
    noise = np.random.normal(0, dist["price_std"])

    unit_price_raw = base * decor_effect * floor_effect * subway_effect * orient_effect * age_effect * area_effect + noise
    unit_price = max(3000, min(50000, int(unit_price_raw / 100) * 100))  # Round to nearest 100

    # Total price
    total_price = round(unit_price * floor_area / 10000, 1)  # 万元

    # Generate community name
    prefix = random.choice(COMMUNITY_PREFIXES)
    suffix = random.choice(COMMUNITY_SUFFIXES)
    community_name = f"{prefix}{suffix}"

    # Area name
    area_name = random.choice(COMMUNITY_AREAS)

    # Listing ID
    listing_id = f"10{random.randint(1000000000, 9999999999)}"

    # Listing time
    month = random.randint(1, 6)
    day = random.randint(1, 28)
    listing_time = f"2026-{month:02d}-{day:02d}"

    # Floor info string
    floor_info = f"{floor_level}(共{total_floors}层)"

    # Title
    title = f"{community_name} {layout_def['layout']} {orientation} {decoration}"

    return {
        "listing_id": listing_id,
        "title": title,
        "community_name": community_name,
        "district": district_name,
        "area_name": area_name,
        "total_price": total_price,
        "unit_price": unit_price,
        "floor_area": floor_area,
        "floor_area_value": floor_area,
        "layout": layout_def["layout"],
        "orientation": orientation,
        "decoration": decoration,
        "floor_info": floor_info,
        "floor_level": floor_level,
        "total_floors": total_floors,
        "construction_year": construction_year,
        "near_subway": near_subway,
        "listing_time": listing_time,
        "listing_link": f"https://cq.lianjia.com/ershoufang/{listing_id}.html",
        "follow_info": f"{random.randint(0, 50)}人关注",
    }


def generate_all(num: int = NUM_LISTINGS, output_path: str = OUTPUT_PATH):
    """Generate all listings and save to CSV."""
    print(f"Generating {num} realistic Chongqing housing listings...")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    fieldnames = [
        "listing_id", "title", "community_name", "district", "area_name",
        "total_price", "unit_price", "floor_area", "floor_area_value",
        "layout", "orientation", "decoration", "floor_info", "floor_level",
        "total_floors", "construction_year", "near_subway", "listing_time",
        "listing_link", "follow_info",
    ]

    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for i in range(num):
            listing = generate_listing(i)
            writer.writerow(listing)

            if (i + 1) % 500 == 0:
                print(f"  Generated {i + 1}/{num} listings...")

    print(f"\nDone! {num} listings saved to {output_path}")

    # Print summary stats
    total_prices = [l["total_price"] for l in [generate_listing(i) for i in range(100)]]
    print(f"  Sample avg total price: {sum(total_prices)/len(total_prices):.1f}万")
    print(f"  Districts covered: {len(DISTRICTS)}")


if __name__ == "__main__":
    generate_all()
