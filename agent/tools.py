from langchain.tools import tool
from typing import List, Dict, Any

# In a real application, these would interact with the actual API endpoints
# For demonstration, these are mock implementations.

@tool
def get_menu_items() -> List[Dict[str, Any]]:
    """
    Returns a list of all available menu items.
    Each item includes 'id', 'name', 'description', 'price', and 'category'.
    """
    return [
        {"id": "1", "name": "Burger", "description": "Classic beef burger", "price": 12.00, "category": "Main"},
        {"id": "2", "name": "Fries", "description": "Crispy golden fries", "price": 4.00, "category": "Side"},
        {"id": "3", "name": "Coke", "description": "Refreshing Coca-Cola", "price": 3.00, "category": "Drink"},
    ]

@tool
def get_menu_item(item_id: str) -> Dict[str, Any]:
    """
    Returns details for a specific menu item by its ID.
    Args:
        item_id (str): The ID of the menu item.
    """
    menu = get_menu_items() # Using the mock function to get menu items
    for item in menu:
        if item["id"] == item_id:
            return item
    return {"error": "Menu item not found"}

@tool
def book_table(customer_name: str, phone_number: str, date: str, time: str, party_size: int) -> Dict[str, Any]:
    """
    Books a table at the restaurant.
    Args:
        customer_name (str): The name of the customer.
        phone_number (str): The contact phone number.
        date (str): The date of the booking (YYYY-MM-DD).
        time (str): The time of the booking (HH:MM).
        party_size (int): The number of guests.
    """
    # Mock booking ID
    booking_id = f"BOOK-{customer_name[:3].upper()}-{date.replace('-', '')}-{time.replace(':', '')}-{party_size}"
    return {
        "id": booking_id,
        "customerName": customer_name,
        "phoneNumber": phone_number,
        "date": date,
        "time": time,
        "partySize": party_size,
        "status": "confirmed"
    }

@tool
def get_booking_status(booking_id: str) -> Dict[str, Any]:
    """
    Retrieves the status of a table booking by its ID.
    Args:
        booking_id (str): The ID of the booking.
    """
    # Mock implementation - in a real scenario, this would query a database
    if "BOOK-" in booking_id:
        return {"id": booking_id, "status": "confirmed", "details": "Your table is ready."}
    return {"error": "Booking not found"}

@tool
def create_order(items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Creates a new food order.
    Args:
        items (List[Dict[str, Any]]): A list of items, each with 'menuItemId' and 'quantity'.
    """
    # Mock order ID and status
    order_id = f"ORDER-{hash(str(items)) % 100000}"
    total = sum(get_menu_item(item['menuItemId'])['price'] * item['quantity'] for item in items if get_menu_item(item['menuItemId']) and 'price' in get_menu_item(item['menuItemId']))
    return {
        "id": order_id,
        "items": items,
        "total": round(total, 2),
        "status": "pending"
    }

@tool
def get_order_status(order_id: str) -> Dict[str, Any]:
    """
    Retrieves the status of a food order by its ID.
    Args:
        order_id (str): The ID of the order.
    """
    # Mock implementation
    if "ORDER-" in order_id:
        return {"id": order_id, "status": "in-progress", "details": "Your order is being prepared."}
    return {"error": "Order not found"}

@tool
def calculate_bill(items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculates the total bill for a list of items, including subtotal, tax, and total.
    Args:
        items (List[Dict[str, Any]]): A list of items, each with 'menuItemId' and 'quantity'.
    """
    subtotal = sum(get_menu_item(item['menuItemId'])['price'] * item['quantity'] for item in items if get_menu_item(item['menuItemId']) and 'price' in get_menu_item(item['menuItemId']))
    tax_rate = 0.08 # Example tax rate
    tax = subtotal * tax_rate
    total = subtotal + tax
    return {
        "subtotal": round(subtotal, 2),
        "tax": round(tax, 2),
        "discount": 0.00, # No discount in this mock
        "total": round(total, 2)
    }
