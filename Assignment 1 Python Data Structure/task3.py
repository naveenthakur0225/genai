# Task 3: Product Pricing (Dictionaries)

# 1. Create a dictionary price_dict where keys are product names and values are prices.
price_dict = {
    "Laptop": 899.99,
    "Wireless Mouse": 29.99,
    "USB-C Hub": 45.50,
    "Mechanical Keyboard": 129.00,
    "Monitor": 249.99,
    "Webcam": 79.99,
}

# 2a. Add a new product with price to price_dict.
price_dict["Headphones"] = 59.99
print("After adding Headphones:", price_dict)

# 2b. Update the price of an existing product.
price_dict["Laptop"] = 849.99
print("After updating Laptop price:", price_dict["Laptop"])

# 2c. Remove a product by name (handle the case when the product does not exist).
product_to_remove = "Webcam"
if product_to_remove in price_dict:
    del price_dict[product_to_remove]
    print(f"Removed '{product_to_remove}'.")
else:
    print(f"Product '{product_to_remove}' does not exist in price_dict.")

# Try removing a non-existent product to demonstrate handling.
product_to_remove = "Tablet"
if product_to_remove in price_dict:
    del price_dict[product_to_remove]
    print(f"Removed '{product_to_remove}'.")
else:
    print(f"Product '{product_to_remove}' does not exist in price_dict.")

# 3. Print the average price of all products (dictionary operations and basic arithmetic).
prices = list(price_dict.values())
total = sum(prices)
count = len(prices)
average_price = total / count if count > 0 else 0
print("Average price:", round(average_price, 2))

