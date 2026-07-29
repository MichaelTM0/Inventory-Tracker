"""
Inventory Tracker Application

Features:
- Load inventory from CSV
- Add products
- Update stock
- Search by category
- Low stock alerts
- Save inventory

Author: Michael
"""
import csv
def load_csv(filename):
    inventory = []
    try:
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    row["quantity"] = float(row["quantity"])
                    row["price"] = float(row["price"])
                    inventory.append(row)
                except ValueError:
                    print("Skipping invalid inventory row.")
            return inventory
    except FileNotFoundError:
        print("No previous Inventory file found.")
        print("Starting with an empty Inventory tracker.")
        return []
    
def show_categories():
    print("\nCategories:")
    print("1. Electronics")
    print("2. Clothing")
    print("3. Food & Drinks")
    print("4. Home & Kitchen")
    print("5. Office Supplies")
    
    
def add_product(inventory):
    """
    Adds a new product to inventory.
    Collects product details from user input.
    """
   
    product = {}

    product["name"] = input("Please enter product name: ").strip().title()

    # Check if product already exists
    for existing_product in inventory:
        if existing_product["name"] == product["name"]:
            print(f"{product['name']} already exists in inventory.")
            return inventory

    while True:
        try:
            product["quantity"] = float(input("Please enter the amount: "))

            if product["quantity"] >= 0:
                break
            else:
                print("Please enter a positive number for quantity!")

        except ValueError:
            print("Please enter a valid number!")

    while True:
        try:
            product["price"] = float(input("Please enter the price: "))

            if product["price"] >= 0:
                break
            else:
                print("Price cannot be negative!")

        except ValueError:
            print("Please enter a valid number!")

    while True:
        show_categories()

        choice = input("Please choose a number (1-5): ")

        if choice == "1":
            product["category"] = "electronics"
            break

        elif choice == "2":
            product["category"] = "clothing"
            break

        elif choice == "3":
            product["category"] = "food & drinks"
            break

        elif choice == "4":
            product["category"] = "home & kitchen"
            break

        elif choice == "5":
            product["category"] = "office supplies"
            break

        else:
            print("Please enter a valid number!")

    product["supplier"] = input("Please list the supplier for this item: ")

    product["last_updated"] = input("Please enter today's date (DD/MM/YY): " )

    inventory.append(product)

    print("Product saved successfully!")

    return inventory
    
def update_stock(inventory):
    found = False
    product_name = input("Which product would you like to update? ").strip().title()
    for product in inventory:
        if product["name"] == product_name:
            found = True
            while True:
                print("\n What would you like to update?")
                print("1.Price")
                print("2. Quantity")
                print("3. Both")
        
                option = input("Please enter a choice(1-3): ")
            
                if option not in ["1", "2", "3"]:
                    print("Please enter a valid choice.")
                    continue
        
                if option in ["1", "3"]:
                    try:
                        new_price = float(input("Please enter the new price: "))
                        if new_price >= 0:
                            product["price"] = new_price
                        else:
                            print("Price cannot be negative!")
                            continue
                    except ValueError:
                        print("Please enter a valid number")
                    
                if option in ["2", "3"]:
                    try:
                        new_quantity = float(input("Please enter a the new quantity: "))
                        if new_quantity >= 0:
                            product["quantity"] = new_quantity
                        else:
                            print("Quantity cannot be negative!")
                            continue
                    except ValueError:
                        print("Please enter a valid number!")
                    
                product["last_updated"] = input("Please enter todays date(DD/MM/YY): ")
                break
    if not found:
        print("Product not found.")
    return inventory

def display_product(product):
    print("\n" + "=" * 40)
    print(f"Product: {product['name']}")
    print(f"Category: {product['category'].title()}")
    print(f"Quantity: {product['quantity']}")
    print(f"Price: ${product['price']:.2f}")
    print(f"Supplier: {product['supplier']}")
    print(f"Last Updated: {product['last_updated']}")
    print("=" * 40)

    
def category_search(inventory):
    while True:

        show_categories()

        answer = input("Please enter a number (1-5): ")

        if answer == "1":
            category = "electronics"

        elif answer == "2":
            category = "clothing"

        elif answer == "3":
            category = "food & drinks"

        elif answer == "4":
            category = "home & kitchen"

        elif answer == "5":
            category = "office supplies"

        else:
            print("Please enter a number 1-5!")
            continue


        found = False

        for product in inventory:

            if product["category"] == category:
                display_product(product)
                found = True


        if not found:
            print("No products exist in this category.")

        break
        
LOW_STOCK_LIMIT = 5  

def check_low_stock(inventory):
    for product in inventory:
        if product["quantity"] <= LOW_STOCK_LIMIT:
            print(f"{product['name']} only has {product['quantity']} left!")
    
def save_csv(inventory, filename):
    if not inventory:
        print("No new inventory to save!")
        return 
    with open(filename, 'w', newline="") as file:
        writer = csv.DictWriter(file, fieldnames = inventory[0].keys())
        
        writer.writeheader()
        
        for product in inventory:
            writer.writerow(product)
    print("Inventory tracker saved successfully!")
    
def main(inventory):
    print("\n" + "=" * 50)
    print("             INVENTORY TRACKER")
    print("=" * 50)
   
    
    while True:
        print("\n" + "="*50)
        print("1. Add Product")
        print("2. Update Stock")
        print("3. Search by category")
        print("4. low alerts")
        print("5. Save and exit")
        print("6.Exit without saving")
        print("="*50)
        
        option = input("Please select a number (1-6): ")
        
        if option == "1":
            add_product(inventory)
        elif option == "2":
            update_stock(inventory)
        elif option == "3":
            category_search(inventory)
        elif option == "4":
            check_low_stock(inventory)
        elif option == "5":
            save_csv(inventory, "inventory.csv")
            print("Goodbye!")
            break
        elif option == "6":
            print("Thanks for using the inventory tracker!")
            break
        else:
            print("Please enter a valid number.")
            
inventory = load_csv("inventory.csv")
main(inventory)
        
        
     