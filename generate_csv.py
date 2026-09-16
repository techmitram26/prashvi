import csv

colors = ["Maroon Red", "Royal Navy", "Mustard Yellow", "Deep Wine", "Emerald Green", "Pastel Pink", "Ivory Cream", "Pista Green", "Peach Coral", "Royal Pink", "Champagne Gold", "Turquoise Blue", "Bottle Green", "Plum Purple"]

saree_titles = [
    "Royal Heritage Bandhani Silk Saree", "Varli Art Pure Organza Saree", "Royal Pink Georgette Party Saree",
    "Handloom Banarasi Zari Silk Saree", "Kanjeevaram Gold Zari Tissue Saree", "Elephant Motif Handwork Linen Saree",
    "Crimson Ajrakh Handcrafted Saree", "Blush Silk Vegan Designer Saree", "Chanderi Floral Printed Tissue Saree",
    "Paithani Silk Peacock Embroidered Saree", "Tussar Silk Hand Block Print Saree", "Sequins Embellished Net Saree"
]

lehenga_titles = [
    "Maharani Velvet Embroidered Lehenga Choli", "Pastel Pink Organza Floral Lehenga", "Mirror Work Silk Bridal Lehenga",
    "Gotapatti Handwork Chanderi Lehenga", "Zardozi Heavy Embroidered Royal Lehenga", "Sequins Glam Evening Lehenga Choli",
    "Traditional Rajasthani Poshak Lehenga", "Champagne Gold Tissue Silk Lehenga"
]

kurta_titles = [
    "Handwoven Chiffon Anarkali Kurta Set", "Green Premium Chinnon Kurta Set", "Orange Premium Farshi Kurta Set",
    "Cream Premium Crepe Kurta Set", "Purple Premium Crepe Straight Kurta Set", "Orange Premium Tissue Silk Kurta Set",
    "Hand Block Printed Cotton Kurta Set", "Embroidered Velvet Straight Kurta Set", "Mirror Work Silk Kurta Sharara Set"
]

poshak_titles = [
    "Rajputi Pure Chiffon Poshak Set", "Hot Pink Bridal Velvet Poshak", "Yellow and Green Premium Chiffon Poshak",
    "Red Premium Heavy Embroidered Poshak", "Royal Heritage Poshak Set"
]

plazzo_titles = [
    "Georgette Embroidered Plazzo Suit Set", "Printed Silk Festive Plazzo Suit", "Chanderi Handwork Kurta Plazzo Set",
    "Mirror Work Designer Plazzo Suit Set"
]

all_product_templates = []

for t in saree_titles:
    all_product_templates.append({"title": t, "type": "Sarees", "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Sarees", "price": "3999.00", "compare": "6999.00", "cost": "1800.00", "prefix": "PRASHVI-SAR"})

for t in lehenga_titles:
    all_product_templates.append({"title": t, "type": "Lehenga Choli", "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Lehengas", "price": "11999.00", "compare": "18999.00", "cost": "5500.00", "prefix": "PRASHVI-LHG"})

for t in kurta_titles:
    all_product_templates.append({"title": t, "type": "Kurta Set", "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Salwar Suits", "price": "3499.00", "compare": "5499.00", "cost": "1500.00", "prefix": "PRASHVI-KRT"})

for t in poshak_titles:
    all_product_templates.append({"title": t, "type": "Poshak", "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear", "price": "8999.00", "compare": "13999.00", "cost": "4000.00", "prefix": "PRASHVI-PSK"})

for t in plazzo_titles:
    all_product_templates.append({"title": t, "type": "Plazzo Set", "category": "Apparel & Accessories > Clothing > Traditional & Ethnic Wear > Salwar Suits", "price": "2999.00", "compare": "4999.00", "cost": "1300.00", "prefix": "PRASHVI-PLZ"})

fieldnames = [
    "Title", "URL handle", "Description", "Vendor", "Product category", "Type", "Tags",
    "Published on online store", "Status", "SKU", "Barcode",
    "Option1 name", "Option1 value", "Option1 Linked To",
    "Option2 name", "Option2 value", "Option2 Linked To",
    "Option3 name", "Option3 value", "Option3 Linked To",
    "Price", "Compare-at price", "Cost per item", "Charge tax", "Tax code",
    "Unit price total measure", "Unit price total measure unit", "Unit price base measure", "Unit price base measure unit",
    "Inventory tracker", "Inventory quantity", "Continue selling when out of stock",
    "Weight value (grams)", "Weight unit for display", "Requires shipping", "Fulfillment service",
    "Product image URL", "Image position", "Image alt text", "Variant image URL", "Gift card",
    "SEO title", "SEO description", "Color (product.metafields.shopify.color-pattern)",
    "Google Shopping / Google product category", "Google Shopping / Gender", "Google Shopping / Age group",
    "Google Shopping / Manufacturer part number (MPN)", "Google Shopping / Ad group name", "Google Shopping / Ads labels",
    "Google Shopping / Condition", "Google Shopping / Custom product",
    "Google Shopping / Custom label 0", "Google Shopping / Custom label 1", "Google Shopping / Custom label 2",
    "Google Shopping / Custom label 3", "Google Shopping / Custom label 4"
]

rows = []
img_index = 1

for idx, p in enumerate(all_product_templates, start=1):
    handle = p["title"].lower().replace(" ", "-").replace("&", "and").replace(",", "").replace("'", "")
    title = p["title"]
    desc = "Handcrafted luxury " + p["type"] + " from PRASHVI THE LABEL. Made with premium fabrics, exquisite embroidery, and timeless Indian craftsmanship."
    tags = p["type"] + ", Festive Wear, Wedding, Bestseller, PRASHVI Couture, Handcrafted"
    
    c1 = colors[(idx * 2) % len(colors)]
    c2 = colors[(idx * 2 + 1) % len(colors)]
    product_colors = [c1, c2]
    
    if p["type"] == "Sarees":
        product_sizes = ["Free Size"]
    else:
        product_sizes = ["Small (S)", "Medium (M)", "Large (L)"]
    
    var_count = 0
    for col in product_colors:
        for sz in product_sizes:
            var_count += 1
            is_first = (var_count == 1)
            
            img_num = (img_index % 6) + 1
            if idx % 2 == 0:
                img_url = "https://pzz1ds-at.myshopify.com/cdn/shop/t/1/assets/collection-0" + str(img_num) + ".jpg"
            else:
                img_url = "https://pzz1ds-at.myshopify.com/cdn/shop/t/1/assets/story-0" + str(img_num) + ".jpg"
            img_index += 1
            
            sku_code = p["prefix"] + "-" + str(idx) + "-" + str(var_count)
            barcode = "890199" + str(idx) + str(var_count)
            
            row = {
                "Title": title if is_first else "",
                "URL handle": handle,
                "Description": desc if is_first else "",
                "Vendor": "PRASHVI THE LABEL" if is_first else "",
                "Product category": p["category"] if is_first else "",
                "Type": p["type"] if is_first else "",
                "Tags": tags if is_first else "",
                "Published on online store": "TRUE" if is_first else "",
                "Status": "active" if is_first else "",
                "SKU": sku_code,
                "Barcode": barcode,
                "Option1 name": "Size" if is_first else "",
                "Option1 value": sz,
                "Option1 Linked To": "",
                "Option2 name": "Color" if is_first else "",
                "Option2 value": col,
                "Option2 Linked To": "product.metafields.shopify.color-pattern" if is_first else "",
                "Option3 name": "", "Option3 value": "", "Option3 Linked To": "",
                "Price": p["price"],
                "Compare-at price": p["compare"],
                "Cost per item": p["cost"],
                "Charge tax": "TRUE", "Tax code": "",
                "Unit price total measure": "", "Unit price total measure unit": "",
                "Unit price base measure": "", "Unit price base measure unit": "",
                "Inventory tracker": "shopify",
                "Inventory quantity": "50",
                "Continue selling when out of stock": "DENY",
                "Weight value (grams)": "800",
                "Weight unit for display": "g",
                "Requires shipping": "TRUE",
                "Fulfillment service": "manual",
                "Product image URL": img_url if is_first else "",
                "Image position": "1" if is_first else "",
                "Image alt text": title + " - " + col if is_first else "",
                "Variant image URL": img_url,
                "Gift card": "FALSE" if is_first else "",
                "SEO title": title + " | PRASHVI THE LABEL Couture" if is_first else "",
                "SEO description": "Shop " + title + " online at PRASHVI THE LABEL. Designer ethnic wear with premium craftsmanship." if is_first else "",
                "Color (product.metafields.shopify.color-pattern)": col,
                "Google Shopping / Google product category": p["category"] if is_first else "",
                "Google Shopping / Gender": "Female" if is_first else "",
                "Google Shopping / Age group": "Adult (13+ years old)" if is_first else "",
                "Google Shopping / Manufacturer part number (MPN)": sku_code if is_first else "",
                "Google Shopping / Ad group name": p["type"] if is_first else "",
                "Google Shopping / Ads labels": "Luxury Ethnic Wear" if is_first else "",
                "Google Shopping / Condition": "New" if is_first else "",
                "Google Shopping / Custom product": "FALSE" if is_first else "",
                "Google Shopping / Custom label 0": "Bestseller" if is_first else "",
                "Google Shopping / Custom label 1": "", "Google Shopping / Custom label 2": "",
                "Google Shopping / Custom label 3": "", "Google Shopping / Custom label 4": ""
            }
            rows.append(row)

csv_filename = "prashvi_products_bulk_import.csv"
with open(csv_filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Generated " + str(len(all_product_templates)) + " products with " + str(len(rows)) + " variant rows in " + csv_filename)
