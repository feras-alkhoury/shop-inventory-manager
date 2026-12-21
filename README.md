
# ByteMart General Store – Inventory Manager

A Python-based inventory management system for a fictional general store.

## Features

- Add products with unique SKU validation.
- Increase or decrease product stock.
- Prevent stock from becoming negative.
- Search products using case-insensitive partial matching.
- Generate low-stock reports sorted by stock quantity.
- Calculate total inventory value in PKR.
- Display inventory in a readable table.
- Demonstrate error handling for duplicate SKUs and overselling.

## Data Structure

The inventory is stored as a list of dictionaries.

Each dictionary represents one product and contains five fields:

- `sku`: Unique product identifier.
- `name`: Product name.
- `category`: Product category.
- `price`: Product price in PKR.
- `stock`: Available quantity.

### Why a List of Dictionaries?

A list of dictionaries keeps related product information together.

Each product has its own dictionary, making it easy to add new products, search for existing ones, and update individual fields.

This approach is also more readable and maintainable than using parallel lists, where product information could accidentally become mismatched.

### Limitation

The inventory currently exists only in memory.

When the program exits, all changes are lost because the data is not saved to a permanent storage system.

**Day 3 improvement:** JSON persistence will allow inventory data to survive after the program closes.

## Project Structure

```text
shop-inventory-manager/
├── main.py
├── README.md
├── .gitignore
└── sample_output.txt
```

## Requirements

- Python 3.10 or later
- No external dependencies

## How to Run

Open a terminal in the project directory and execute:

```bash
python main.py
```

The program runs a demonstration covering all inventory operations, including successful transactions and deliberate error cases.

## Example Operations

1. Add a Bluetooth speaker.
2. Increase wireless mouse stock.
3. Process a USB-C cable sale.
4. Search for products containing "cable".
5. Generate a low-stock report.
6. Calculate total inventory value.
7. Attempt to add a duplicate SKU.
8. Attempt to sell more stock than available.

## Author

Feras Alkhoury
