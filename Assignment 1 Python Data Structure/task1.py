# Task 1: Product Collections (Lists & Tuples)

# 1. Create a list named products containing at least 6 product names (strings).
products = [
    "Laptop",
    "Wireless Mouse",
    "USB-C Hub",
    "Mechanical Keyboard",
    "Monitor",
    "Webcam",
]

# 2. Create a tuple named sample_product that stores (product_name, price, category) for one product.
sample_product = ("Laptop", 899.99, "Electronics")

# 3. Print the 2nd and last product from the products list.
print("2nd product:", products[1])
print("Last product:", products[-1])

# 4. Append two new product names to products and then print the updated list.
products.append("Headphones")
products.append("SSD Drive")
print("Updated products list:", products)

# Extra: Convert sample_product into a list, change its price, and convert it back to a tuple.
sample_list = list(sample_product)
sample_list[1] = 749.99  # Change price
sample_product = tuple(sample_list)
print("Updated sample_product:", sample_product)
