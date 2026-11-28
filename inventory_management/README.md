# ShopSmart Inventory Management System

This project demonstrates object-oriented programming in Python by modeling ShopSmart products and customer orders.

## Classes

### `Product`

- Stores product details and a class-level inventory.
- Adds products with auto-incrementing IDs.
- Updates quantity, price, or supplier information.
- Deletes products from inventory.

### `Order`

- Stores an order ID, product tuples, and optional customer information.
- Places one-product orders while checking inventory availability and reducing stock.

## Example

```python
from inventory_management import Product, Order

p1 = Product.add_product("Laptop", "Electronics", 50, 1000, "Supplier A")
update_p1 = Product.update_product(1, quantity=45, price=950)

order = Order(order_id=1, products=[])
order_placement = order.place_order(1, 2, customer_info="John Doe")

delete_p1 = Product.delete_product(1)
```

Run the module directly if desired:

```bash
python inventory_management.py
```
