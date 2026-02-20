# Task 4: Combined Operations

# Data: products list and price_dict (aligned with tasks 1 & 3).
products = [
    "Laptop",
    "Wireless Mouse",
    "USB-C Hub",
    "Mechanical Keyboard",
    "Monitor",
    "Webcam",
]
price_dict = {
    "Laptop": 899.99,
    "Wireless Mouse": 29.99,
    "USB-C Hub": 45.50,
    "Mechanical Keyboard": 129.00,
    "Monitor": 249.99,
    "Webcam": 79.99,
}
# Parallel list: category for each product (same order as products).
categories = [
    "Electronics",
    "Accessories",
    "Accessories",
    "Accessories",
    "Electronics",
    "Electronics",
]

# 1. Create a list of tuples catalog: (product_name, price, category).
catalog = [
    (product, price_dict[product], categories[i])
    for i, product in enumerate(products)
]
print("Catalog:", catalog)

# 2. From catalog, create category_to_products: category -> list of product names.
category_to_products = {}
for product_name, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(product_name)
print("Category to products:", category_to_products)

# 3. Print all products in the category that has the maximum number of products.
max_category = max(
    category_to_products,
    key=lambda c: len(category_to_products[c]),
)
products_in_max_category = category_to_products[max_category]
print(
    "Category with maximum number of products:",
    max_category,
    "->",
    products_in_max_category,
)
