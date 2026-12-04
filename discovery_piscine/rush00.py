
# ==========================================
# INVENTORY MANAGEMENT SYSTEM
# Rush00 - Python Application
# ==========================================

# List to store all products
products = []


# 1. Display Main Menu
def show_menu():
    print("\n" + "=" * 45)
    print("       INVENTORY MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Remove Product")
    print("5. Search & Summary")
    print("6. Exit")
    print("=" * 45)


# 2. Find product by ID
def find_product(product_id, product_list):
    for product in product_list:
        if product["id"] == product_id:
            return product
    return None


# 3. Get valid number
def get_number(message, allow_zero=True):
    while True:
        try:
            number = float(input(message))

            if number < 0:
                print("Error: Negative values are not allowed.")

            elif not allow_zero and number == 0:
                print("Error: Value must be greater than zero.")

            else:
                return number

        except ValueError:
            print("Error: Please enter a valid number.")


# 4. Add Product
def add_product(product_list):
    print("\n--- ADD PRODUCT ---")

    product_id = input("Enter Product ID: ").strip()

    if not product_id:
        print("Error: Product ID cannot be empty.")
        return

    if find_product(product_id, product_list):
        print("Error: Product ID already exists.")
        return

    name = input("Enter Product Name: ").strip()

    if not name:
        print("Error: Product name cannot be empty.")
        return

    category = input("Enter Category: ").strip()

    if not category:
        print("Error: Category cannot be empty.")
        return

    price = get_number("Enter Price: ", False)
    quantity = int(get_number("Enter Quantity: "))

    # Dictionary stores product information
    product = {
        "id": product_id,
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity
    }

    product_list.append(product)

    print("\nProduct added successfully!")


# 5. View Products
def view_products(product_list):
    print("\n--- PRODUCT LIST ---")

    if not product_list:
        print("No products available.")
        return

    print("-" * 75)
    print(f"{'ID':<12}{'NAME':<20}{'CATEGORY':<15}{'PRICE':>12}{'QTY':>8}")
    print("-" * 75)

    for product in product_list:
        print(
            f"{product['id']:<12}"
            f"{product['name']:<20}"
            f"{product['category']:<15}"
            f"{product['price']:>12.2f}"
            f"{product['quantity']:>8}"
        )

    print("-" * 75)


# 6. Update Product
def update_product(product_list):
    print("\n--- UPDATE PRODUCT ---")

    product_id = input("Enter Product ID to update: ").strip()

    product = find_product(product_id, product_list)

    if product is None:
        print("Error: Product not found.")
        return

    print("\nCurrent Product Information:")
    print(product)

    print("\n1. Update Name")
    print("2. Update Category")
    print("3. Update Price")
    print("4. Update Quantity")

    choice = input("Choose field to update: ").strip()

    if choice == "1":
        new_name = input("Enter new name: ").strip()

        if new_name:
            product["name"] = new_name
            print("Name updated successfully!")
        else:
            print("Error: Name cannot be empty.")

    elif choice == "2":
        new_category = input("Enter new category: ").strip()

        if new_category:
            product["category"] = new_category
            print("Category updated successfully!")
        else:
            print("Error: Category cannot be empty.")

    elif choice == "3":
        product["price"] = get_number("Enter new price: ", False)
        print("Price updated successfully!")

    elif choice == "4":
        product["quantity"] = int(
            get_number("Enter new quantity: ")
        )
        print("Quantity updated successfully!")

    else:
        print("Invalid menu choice.")


# 7. Remove Product
def remove_product(product_list):
    print("\n--- REMOVE PRODUCT ---")

    product_id = input("Enter Product ID to remove: ").strip()

    product = find_product(product_id, product_list)

    if product is None:
        print("Error: Product not found.")
        return

    confirm = input(
        f"Are you sure you want to delete {product['name']}? (y/n): "
    ).strip().lower()

    if confirm == "y":
        product_list.remove(product)
        print("Product removed successfully!")

    elif confirm == "n":
        print("Delete cancelled.")

    else:
        print("Invalid confirmation.")


# 8. Search and Summary
def search_and_summary(product_list):
    print("\n--- SEARCH & SUMMARY ---")

    if not product_list:
        print("No products available.")
        return

    keyword = input("Enter product name or category: ").strip().lower()

    matching_products = []

    # Search algorithm
    for product in product_list:
        if (keyword in product["name"].lower()
                or keyword in product["category"].lower()):
            matching_products.append(product)

    print("\n--- SEARCH RESULTS ---")

    if matching_products:
        for product in matching_products:
            print(
                f"ID: {product['id']} | "
                f"Name: {product['name']} | "
                f"Price: {product['price']:.2f} | "
                f"Quantity: {product['quantity']}"
            )
    else:
        print("No matching products found.")

    # Data processing
    total_products = len(product_list)

    total_quantity = sum(
        product["quantity"] for product in product_list
    )

    total_value = sum(
        product["price"] * product["quantity"]
        for product in product_list
    )

    average_price = sum(
        product["price"] for product in product_list
    ) / total_products

    # Sorting algorithm
    sorted_products = sorted(
        product_list,
        key=lambda item: item["quantity"]
    )

    print("\n--- INVENTORY SUMMARY ---")
    print(f"Total Product Types: {total_products}")
    print(f"Total Items in Stock: {total_quantity}")
    print(f"Total Inventory Value: {total_value:.2f}")
    print(f"Average Product Price: {average_price:.2f}")

    print("\n--- LOWEST STOCK PRODUCTS ---")

    for product in sorted_products[:3]:
        print(
            f"{product['name']} - "
            f"{product['quantity']} items"
        )

    # Additional validation rule
    low_stock = [
        product for product in product_list
        if product["quantity"] <= 5
    ]

    if low_stock:
        print("\nWarning: Some products have low stock!")

        for product in low_stock:
            print(
                f"{product['name']} "
                f"({product['quantity']} left)"
            )
    else:
        print("\nAll products have sufficient stock.")


# 9. Main Program
def main():
    print("Welcome to Inventory Management System!")

    while True:
        show_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_product(products)

        elif choice == "2":
            view_products(products)

        elif choice == "3":
            update_product(products)

        elif choice == "4":
            remove_product(products)

        elif choice == "5":
            search_and_summary(products)

        elif choice == "6":
            print("\nThank you for using our system!")
            print("Goodbye!")
            break

        else:
            print("\nError: Invalid menu choice.")
            print("Please select a number between 1 and 6.")


# Start Application
if __name__ == "__main__":
    main()

