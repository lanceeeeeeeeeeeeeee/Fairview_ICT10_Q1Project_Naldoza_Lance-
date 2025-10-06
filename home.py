from pyscript import display, document

# info/data for the displaying of business info
restaurant_name = "Judah-san Milkshake Shop"   # str
owner_name = "Lance Naldoza"                   # str
year_established = 2025                        # int

# product names 
product_names = ["Strawberry Shake", "Oreo Shake", "Banana Shake", "Chocolate Shake", "Mango Shake"]  # list

# product prices
menu_prices = {                                # dict
    "Strawberry Shake": 120.00,
    "Oreo Shake": 140.00,
    "Banana Shake": 110.00,
    "Chocolate Shake": 135.00,
    "Mango Shake": 130.00
}

business_hours = "Open daily: 10:00 AM - 9:00 PM"   # str
common_allergens = ["Dairy", "Nuts", "Gluten"]      # list
tax_rate = 0.08                                     # float
has_delivery = True                                 # bool

# displaying of business info to webpage
document.getElementById("shopName").innerText = restaurant_name
document.getElementById("ownerName").innerText = owner_name
document.getElementById("yearEstablished").innerText = str(year_established)

# menu table display
menu_table = document.getElementById("menuPrices")
for item, price in menu_prices.items():
    menu_table.innerHTML += f"<tr><td>{item}</td><td>₱{price:.2f}</td></tr>"

# lists of products display
products_ul = document.getElementById("productNames")
for product in product_names:
    products_ul.innerHTML += f"<li>{product}</li>"

# allergens display
allergens_ul = document.getElementById("commonAllergens")
for allergen in common_allergens:
    allergens_ul.innerHTML += f"<li>{allergen}</li>"

# business hours, tax, and delivery display
display(business_hours, target="businessHours")
display(f"{tax_rate*100:.0f}%", target="taxRate")

delivery_span = document.getElementById("delivery")
delivery_span.innerHTML = (
    '<span class="badge bg-success">Available</span>'
    if has_delivery
    else '<span class="badge bg-danger">Not Available</span>'
)
