from pyscript import document

# data for menu prices
menu_prices = {  # dict
    "Strawberry Shake": 120,
    "Oreo Shake": 140,
    "Banana Shake": 110,
    "Chocolate Shake": 135,
    "Mango Shake": 130
}

# generating the summary of order
def generate_order(e):
    """triggered after place order is pressed
    collects user info, selected items, shows summary, and computes total"""
    
    # gets details from input fields, will default to N/A if left blank
    name = document.getElementById("name").value or "N/A"
    address = document.getElementById("address").value or "N/A"
    contact = document.getElementById("contact").value or "N/A"

    # gets details from checkboxes
    checkboxes = document.querySelectorAll(".food-options input[type='checkbox']")
    selected_items = [cb.value for cb in checkboxes if cb.checked] 

    # calculate total cost (float)
    total = sum(menu_prices[item] for item in selected_items)

    # order list, defaults to "No item selected." if left blank
    items_list = (
        "\n".join([f"- {item} (₱{menu_prices[item]})" for item in selected_items])
        if selected_items
        else "No items selected."
    )

    # the full order summary
    summary_text = f""" Customer Information
      Name: {name}
      Address: {address}
      Contact: {contact}

      Order Summary 
      {items_list}

      Total: ₱{total:.2f}
      """


    # displays the summary
    document.getElementById("summary").innerText = summary_text
