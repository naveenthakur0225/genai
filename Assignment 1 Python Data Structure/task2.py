# Task 2: Categories (Sets)

# Product names don't contain categories, so we use a parallel list of categories.
products = [
    "Laptop",
    "Wireless Mouse",
    "USB-C Hub",
    "Mechanical Keyboard",
    "Monitor",
    "Webcam",
]
categories = [
    "Electronics",
    "Electronics",
    "Electronics",
    "Electronics",
    "Electronics",
    "Electronics",
]

# 1. Create a set of categories called categories_set from the categories list.
categories_set = set(categories)
print("Categories set:", categories_set)

# 2. Add a new category and show that duplicates are ignored.
categories_set.add("Accessories")
print("After adding 'Accessories':", categories_set)
categories_set.add("Electronics")  # Duplicate - will be ignored
print("After adding duplicate 'Electronics':", categories_set)

# 3. Check whether a category exists in the set (print a boolean result).
has_electronics = "Electronics" in categories_set
has_funriture = "Furniture" in categories_set
print("'Electronics' in set:", has_electronics)
print("'Furniture' in set:", has_funriture)
