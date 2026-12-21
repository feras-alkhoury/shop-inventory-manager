
from decimal import Decimal, InvalidOperation

inventory = [
    {"sku": "BM001", "name": "Wireless Mouse", "category": "Electronics", "price": 1250, "stock": 12},
    {"sku": "BM002", "name": "Mechanical Keyboard", "category": "Electronics", "price": 4500, "stock": 4},
    {"sku": "BM003", "name": "USB-C Cable", "category": "Accessories", "price": 350, "stock": 25},
    {"sku": "BM004", "name": "Laptop Stand", "category": "Accessories", "price": 1800, "stock": 3},
    {"sku": "BM005", "name": "Notebook A5", "category": "Stationery", "price": 200, "stock": 30},
    {"sku": "BM006", "name": "Ballpoint Pen", "category": "Stationery", "price": 75, "stock": 50},
    {"sku": "BM007", "name": "Desk Lamp", "category": "Home", "price": 2200, "stock": 5},
    {"sku": "BM008", "name": "Water Bottle", "category": "Lifestyle", "price": 650, "stock": 8},
    {"sku": "BM009", "name": "Phone Holder", "category": "Accessories", "price": 450, "stock": 2},
    {"sku": "BM010", "name": "Power Bank", "category": "Electronics", "price": 3200, "stock": 7},
]



def add_product(sku, name, category, price, stock):
    """Add a new product after validating its information."""

    if not isinstance(sku, str) or not sku.strip():
        print("Error: SKU must be a non-empty string.")
        return False

    if not isinstance(name, str) or not name.strip():
        print("Error: Product name cannot be empty.")
        return False

    if not isinstance(category, str) or not category.strip():
        print("Error: Category cannot be empty.")
        return False

    if isinstance(price, bool) or not isinstance(price, (int, float, Decimal)):
        print("Error: Price must be a valid number.")
        return False

    try:
        price = Decimal(str(price))
    except InvalidOperation:
        print("Error: Invalid price.")
        return False

    if not price.is_finite() or price < 0:
        print("Error: Price must be finite and non-negative.")
        return False

    if not isinstance(stock, int) or isinstance(stock, bool):
        print("Error: Stock must be a whole number.")
        return False

    if stock < 0:
        print("Error: Stock cannot be negative.")
        return False

    sku = sku.strip()

    if any(product["sku"] == sku for product in inventory):
        print(f"Error: Product with SKU '{sku}' already exists.")
        return False

    product = {
        "sku": sku,
        "name": name.strip(),
        "category": category.strip(),
        "price": price,
        "stock": stock
    }

    inventory.append(product)

    print(f"Success: '{name.strip()}' added to inventory.")
    return True



def update_stock(sku, quantity_change):
    """Increase or decrease stock without allowing negative inventory."""

    if not isinstance(quantity_change, int) or isinstance(quantity_change, bool):
        print("Error: Quantity change must be an integer.")
        return False

    if quantity_change == 0:
        print("Notice: No stock change requested.")
        return False

    for product in inventory:
        if product["sku"] == sku:

            new_stock = product["stock"] + quantity_change

            if new_stock < 0:
                print(
                    f"Error: Insufficient stock for '{product['name']}'. "
                    f"Available: {product['stock']}, "
                    f"Requested: {abs(quantity_change)}."
                )
                return False

            product["stock"] = new_stock

            action = "increased" if quantity_change > 0 else "decreased"

            print(
                f"Success: Stock for '{product['name']}' {action}. "
                f"New stock: {new_stock}."
            )
            return True

    print(f"Error: Product with SKU '{sku}' was not found.")
    return False


def search_products(keyword):
    """Search product names using case-insensitive partial matching."""

    keyword = keyword.strip().casefold()

    if not keyword:
        print("Error: Search keyword cannot be empty.")
        return []

    results = [
        product for product in inventory
        if keyword in product["name"].casefold()
    ]

    print(f"\nSearch results for '{keyword}':")

    if not results:
        print("No matching products found.")
        return []

    for product in results:
        print(
            f"- {product['name']} | SKU: {product['sku']} | "
            f"Stock: {product['stock']}"
        )

    return results


def low_stock_report(threshold=5):
    """Return products at or below the threshold, sorted by stock."""

    if threshold < 0:
        print("Error: Threshold cannot be negative.")
        return []

    low_stock = [
        product for product in inventory
        if product["stock"] <= threshold
    ]

    low_stock.sort(key=lambda product: product["stock"])

    print(f"\nLOW STOCK REPORT (Threshold: {threshold})")
    print("-" * 55)

    if not low_stock:
        print("All products have sufficient stock.")
        return []

    for product in low_stock:
        print(
            f"{product['name']:<25} "
            f"Stock: {product['stock']}"
        )

    return low_stock


def inventory_value():
    """Calculate and return the total value of available inventory."""

    total = sum(
        Decimal(str(product["price"])) * product["stock"]
        for product in inventory
    )

    formatted_total = f"PKR {total:,.2f}"

    print(f"\nTotal Inventory Value: {formatted_total}")

    return formatted_total


def display_inventory():
    """Display all products in a readable table."""

    print("\nCURRENT INVENTORY")
    print("-" * 90)
    print(
        f"{'SKU':<10} {'Product':<25} {'Category':<15} "
        f"{'Price (PKR)':>15} {'Stock':>8}"
    )
    print("-" * 90)

    for product in inventory:
        print(
            f"{product['sku']:<10} "
            f"{product['name']:<25} "
            f"{product['category']:<15} "
            f"{product['price']:>15,.2f} "
            f"{product['stock']:>8}"
        )

    print("-" * 90)



def main():
    """Demonstrate all inventory management operations."""

    print("=" * 55)
    print("       BYTEMART GENERAL STORE")
    print("          INVENTORY MANAGER")
    print("=" * 55)

    # 1. Display initial inventory
    display_inventory()

    # 2. Add a new product
    print("\n[1] ADD PRODUCT")
    add_product(
        "BM011",
        "Bluetooth Speaker",
        "Electronics",
        2800,
        10
    )

    # 3. Update stock
    print("\n[2] UPDATE STOCK")
    update_stock("BM001", 5)
    update_stock("BM003", -3)

    # 4. Search products
    print("\n[3] SEARCH PRODUCTS")
    search_products("cAbLe")

    # 5. Generate low-stock report
    print("\n[4] LOW STOCK REPORT")
    low_stock_report()

    # 6. Calculate inventory value
    print("\n[5] INVENTORY VALUATION")
    inventory_value()

    # 7. Demonstrate duplicate SKU protection
    print("\n[6] ERROR HANDLING: DUPLICATE SKU")
    add_product(
        "BM001",
        "Gaming Mouse",
        "Electronics",
        2000,
        5
    )

    # 8. Demonstrate overselling protection
    print("\n[7] ERROR HANDLING: OVERSOLD PRODUCT")
    update_stock("BM004", -10)

    # 9. Display final inventory
    print("\n[8] FINAL INVENTORY")
    display_inventory()

    print("\nInventory management demonstration completed.")


if __name__ == "__main__":
    main()
