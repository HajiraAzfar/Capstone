from bs4 import BeautifulSoup
import csv, re, os

os.makedirs("generated_data", exist_ok=True)

# HTML file padho
with open("competitor_catalog.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")

cards = soup.find_all("div", class_="product-card")
results = []

for card in cards:
    name     = card.find("span", class_="product-name").get_text(strip=True)
    category = card.find("span", class_="category").get_text(strip=True)
    price_raw= card.find("span", class_="price").get_text(strip=True)
    price    = float(re.sub(r"[^\d.]", "", price_raw.replace(",", "")))

    results.append({
        "competitor_product_id": card.get("data-id"),
        "product_name":          name,
        "category":              category,
        "competitor_price_pkr":  price
    })
    print(f"  Scraped: {name} → PKR {price:,.0f}")

# CSV mein save karo
with open("generated_data/competitor_prices.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print(f"\n✅ {len(results)} products scraped!")
print("   Saved: generated_data/competitor_prices.csv")