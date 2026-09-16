import csv
import re
import os

# Define the products data given by user & mapped to catalog folders
products_data = [
    {
        "title": "Taal",
        "folder": "Taal",
        "type": "Lehenga",
        "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Lehengas",
        "description": "Taal is an elegant festive ensemble crafted in premium Jaipur cotton, beautifully paired with a luxurious pure Uppada silk dupatta. The combination brings together the comfort and graceful texture of cotton with the timeless richness of Uppada silk.\n\nThe outfit features a generous 9-metre flare, creating a beautiful, flowing silhouette with an effortlessly regal fall. The accompanying 2.5-metre Uppada silk dupatta adds a refined touch and completes the look with its rich, sophisticated appeal.\n\nDesigned for festive celebrations, traditional occasions and elegant gatherings, Taal is a statement ensemble for those who appreciate understated luxury and timeless Indian craftsmanship.\n\nDetails:\nFabric: Jaipur Cotton\nDupatta: Pure Uppada Silk\nDupatta Length: 2.5 metres\nFlare: 9 metres\nOccasion: Festive | Wedding | Traditional Celebrations",
        "tags": "Women, ethnic, Lehenga, Jaipur Cotton, Uppada Silk",
        "base_sku": "Taal-T",
        "barcode": "99887712",
        "sizes": ["32", "34", "46"],
        "colors": ["Yellow"],
        "price": "20600",
        "cost": "16500",
        "qty": 16,
        "weight_g": 1400
    },
    {
        "title": "Rangoli",
        "folder": "Rangoli",
        "type": "Lehenga",
        "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Lehengas",
        "description": "Rangoli is a graceful festive ensemble crafted in luxurious slub silk, paired with a delicate Chinon silk dupatta. The rich texture of slub silk lends the outfit an elegant, structured fall, while the soft Chinon silk dupatta adds fluidity and sophistication.\n\nDesigned with a generous 9-metre flare, Rangoli creates a beautiful, voluminous silhouette that moves effortlessly with every step. The 2.5-metre Chinon silk dupatta completes the ensemble with an elegant, flowing finish.\n\nPerfect for festive celebrations, weddings and special occasions, Rangoli brings together timeless Indian elegance and contemporary sophistication.\n\nDetails:\nFabric: Slub Silk\nDupatta: Chinon Silk\nDupatta Length: 2.5 metres\nFlare: 9 metres\nOccasion: Festive | Wedding | Special Occasions",
        "tags": "Women, ethnic, Lehenga, Slub Silk, Chinon Silk",
        "base_sku": "Rangoli-R",
        "barcode": "99887713",
        "sizes": ["32", "34", "46"],
        "colors": ["Green"],
        "price": "15900",
        "cost": "12700",
        "qty": 17,
        "weight_g": 1500
    },
    {
        "title": "Motimel",
        "folder": "Motimehel",
        "type": "Lehenga",
        "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Lehengas",
        "description": "Motimel is an exquisite expression of timeless Indian elegance, crafted in breathable Khadi Cotton and adorned with delicate Chikankari detailing. The natural texture of khadi beautifully complements the intricate craftsmanship, creating an ensemble that feels both graceful and effortlessly sophisticated.\n\nFeaturing a generous 9-metre flare, the outfit creates a beautifully fluid and voluminous silhouette. The ensemble is paired with a long blouse featuring intricate neckline work, adding a refined and distinctive touch to the overall look.\n\nElegant yet rooted in tradition, Motimel is perfect for festive celebrations, intimate weddings, traditional gatherings and special occasions.\n\nDetails:\nFabric: Khadi Cotton\nWork: Chikankari\nFlare: 9 metres\nBlouse: Long blouse with detailed neckline work\nOccasion: Festive | Wedding | Traditional Celebrations",
        "tags": "Women, ethnic, Lehenga, Khadi Cotton, Chikankari",
        "base_sku": "Motimel-M",
        "barcode": "99887714",
        "sizes": ["32", "34", "46"],
        "colors": ["White"],
        "price": "20600",
        "cost": "16500",
        "qty": 18,
        "weight_g": 1600
    },
    {
        "title": "Kalamkari",
        "folder": "Kalmkari",
        "type": "Lehenga",
        "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Lehengas",
        "description": "Kalamkari celebrates the beauty of traditional Indian artistry with a luxurious blend of Kalamkari Bombay Silk and textured Slub Silk. The rich character of Kalamkari adds a timeless, handcrafted appeal, while the slub texture brings depth and an elegant fall to the ensemble.\n\nThe outfit features a generous 9-metre flare, creating a graceful and voluminous silhouette that moves beautifully. Paired with a flowing 2.5-metre Georgette dupatta, the ensemble is finished with an effortlessly elegant and sophisticated look.\n\nPerfect for festive occasions, weddings and traditional celebrations, Kalamkari is a statement of heritage-inspired elegance with a refined contemporary feel.\n\nDetails:\nFabric: Kalamkari Bombay Silk with Slub Silk\nDupatta: Georgette\nDupatta Length: 2.5 metres\nFlare: 9 metres\nOccasion: Festive | Wedding | Traditional Celebrations",
        "tags": "Women, ethnic, Lehenga, Kalamkari, Slub Silk",
        "base_sku": "Kalamkari-K",
        "barcode": "99887715",
        "sizes": ["32", "34", "46"],
        "colors": ["Pink"],
        "price": "22800",
        "cost": "18200",
        "qty": 19,
        "weight_g": 1700
    },
    {
        "title": "Raagini",
        "folder": "Ragini",
        "type": "Lehenga",
        "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Lehengas",
        "description": "Raagini is an elegant celebration of Indian craftsmanship, beautifully crafted in a luxurious combination of Slub Silk and Banarasi fabric. The textured richness of slub silk blends beautifully with the timeless grandeur of Banarasi, creating an ensemble that feels both regal and contemporary.\n\nFeaturing a dramatic 9-metre double flare, Raagini offers exceptional volume and movement, creating a graceful and statement-making silhouette with every step.\n\nPerfect for festive celebrations, weddings and special occasions, Raagini brings together the richness of traditional textiles with an effortlessly sophisticated silhouette.\n\nDetails:\nFabric: Slub Silk with Banarasi\nFlare: 9 metres\nDesign: Double Flare\nOccasion: Festive | Wedding | Traditional Celebrations",
        "tags": "Women, ethnic, Lehenga, Slub Silk, Banarasi",
        "base_sku": "Raagini-R",
        "barcode": "99887716",
        "sizes": ["32", "34", "46"],
        "colors": ["Yellow", "Green"],
        "price": "14900",
        "cost": "12000",
        "qty": 20,
        "weight_g": 1800
    }
]

headers = [
    "Handle", "Title", "Body (HTML)", "Vendor", "Product Category", "Type", "Tags",
    "Published", "Option1 Name", "Option1 Value", "Option2 Name", "Option2 Value",
    "Option3 Name", "Option3 Value", "Variant SKU", "Variant Grams",
    "Variant Inventory Tracker", "Variant Inventory Qty", "Variant Inventory Policy",
    "Variant Fulfillment Service", "Variant Price", "Variant Compare At Price",
    "Variant Requires Shipping", "Variant Taxable", "Variant Barcode",
    "Image Src", "Image Position", "Image Alt Text", "Gift Card",
    "SEO Title", "SEO Description", "Google Shopping / Google Product Category",
    "Google Shopping / Gender", "Google Shopping / Age Group", "Google Shopping / MPN",
    "Google Shopping / Condition", "Google Shopping / Custom Product", "Status"
]

rows = []

for p in products_data:
    handle = p["title"].lower().replace(" ", "-")
    title = p["title"]
    desc_html = "<p>" + p["description"].replace("\n\n", "</p><p>").replace("\n", "<br>") + "</p>"
    vendor = "PRASHVI THE LABEL"
    cat = p["category"]
    ptype = p["type"]
    tags = p["tags"]
    price = str(p["price"])
    cost = str(p["cost"])
    barcode = p["barcode"]
    qty = str(p["qty"])
    weight = str(p["weight_g"])
    
    variant_index = 0
    total_variants = len(p["colors"]) * len(p["sizes"])
    
    for color in p["colors"]:
        for size in p["sizes"]:
            variant_index += 1
            is_first_row = (variant_index == 1)
            
            sku = f"{p['base_sku']}-{color[:3].upper()}-{size}"
            var_barcode = f"{barcode}-{variant_index}" if len(p["colors"]) > 1 else barcode
            
            row = {
                "Handle": handle,
                "Title": title if is_first_row else "",
                "Body (HTML)": desc_html if is_first_row else "",
                "Vendor": vendor if is_first_row else "",
                "Product Category": cat if is_first_row else "",
                "Type": ptype if is_first_row else "",
                "Tags": tags if is_first_row else "",
                "Published": "TRUE" if is_first_row else "",
                "Option1 Name": "Size" if is_first_row else "",
                "Option1 Value": size,
                "Option2 Name": "Color" if is_first_row else "",
                "Option2 Value": color,
                "Option3 Name": "",
                "Option3 Value": "",
                "Variant SKU": sku,
                "Variant Grams": weight,
                "Variant Inventory Tracker": "shopify",
                "Variant Inventory Qty": qty,
                "Variant Inventory Policy": "deny",
                "Variant Fulfillment Service": "manual",
                "Variant Price": price,
                "Variant Compare At Price": "",
                "Variant Requires Shipping": "TRUE",
                "Variant Taxable": "TRUE",
                "Variant Barcode": var_barcode,
                "Image Src": "",  # Standard Shopify CSV uses separate image rows or empty if no URL uploaded yet
                "Image Position": "1" if is_first_row else "",
                "Image Alt Text": f"{title} - {color}" if is_first_row else "",
                "Gift Card": "FALSE" if is_first_row else "",
                "SEO Title": f"{title} | PRASHVI THE LABEL" if is_first_row else "",
                "SEO Description": f"Shop {title} Lehenga at PRASHVI THE LABEL." if is_first_row else "",
                "Google Shopping / Google Product Category": cat if is_first_row else "",
                "Google Shopping / Gender": "Female" if is_first_row else "",
                "Google Shopping / Age Group": "Adult" if is_first_row else "",
                "Google Shopping / MPN": sku if is_first_row else "",
                "Google Shopping / Condition": "New" if is_first_row else "",
                "Google Shopping / Custom Product": "FALSE" if is_first_row else "",
                "Status": "active" if is_first_row else ""
            }
            rows.append(row)

output_file = "prashvi_products_corrected.csv"
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(rows)

print(f"Successfully generated {output_file} with {len(rows)} valid variant rows!")
