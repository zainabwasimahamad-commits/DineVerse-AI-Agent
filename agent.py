import json
from pathlib import Path

# =====================================
# LOAD RESTAURANT DATA
# =====================================

BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "knowledge_base.json", "r", encoding="utf-8") as file:
    DATA = json.load(file)


# =====================================
# DINBOT AI RESPONSE
# =====================================

def dinebot_response(message):

    message = message.lower().strip()

    restaurant = DATA["restaurant"]
    menu = DATA["menu"]

    # ---------------------------------
    # GREETINGS
    # ---------------------------------

    if any(word in message for word in [
        "hello", "hi", "salam", "hey", "assalam"
    ]):
        return (
            f"Welcome to {restaurant['name']}! "
            "I am DineBot. How can I help you today?"
        )

    # ---------------------------------
    # OPENING HOURS
    # ---------------------------------

    if any(word in message for word in [
        "timing", "hours", "open", "close", "closing time"
    ]):
        return (
            f"Our opening hours are "
            f"{restaurant['opening_hours']}."
        )
    # ---------------------------------
    # RESTAURANT LOCATION
    # ---------------------------------

    if any(word in message for word in [
        "location",
        "address",
        "where are you",
        "restaurant address",
        "where is your restaurant"
    ]):
        return (
            f"Our restaurant is located at "
            f"{restaurant['address']}."
        )
    # ---------------------------------
    # DELIVERY INFORMATION
    # ---------------------------------

    if any(word in message for word in [
        "delivery",
        "deliver",
        "deleviry",
        "delivary",
        "shipping",
        "home delivery",
        "delivery fee",
        "delivery time"
    ]):
        return (
            f"Our delivery time is "
            f"{restaurant['delivery_time']}. "
            f"Delivery fee is PKR "
            f"{restaurant['delivery_fee']}."
        )

    # ---------------------------------
    # MENU
    # ---------------------------------

    if any(word in message for word in [
        "menu", "food", "dishes", "available food"
    ]):
        response = "Here is our menu:\n\n"

        for item in menu:
            response += (
                f"🍽️ {item['name']} — "
                f"PKR {item['price']}\n"
            )

        return response

    # ---------------------------------
    # FOOD PRICE AND DESCRIPTION
    # ---------------------------------

    for item in menu:

        food_name = item["name"].lower()

        if food_name in message:
            return (
                f"{item['name']} costs "
                f"PKR {item['price']}.\n\n"
                f"{item['description']}"
            )

    # ---------------------------------
    # RESERVATIONS
    # ---------------------------------

    if any(word in message for word in [
        "reservation",
        "booking",
        "book a table",
        "reserve",
        "table"
    ]):
        return (
            "You can reserve a table through "
            "our Reservations section."
        )

    # ---------------------------------
    # FOOD ORDERS
    # ---------------------------------

    if any(word in message for word in [
        "order",
        "buy",
        "purchase",
        "place order"
    ]):
        return (
            "You can place your food order "
            "through our Order section."
        )

    # ---------------------------------
    # COMPLAINTS
    # ---------------------------------

    if any(word in message for word in [
        "complaint",
        "problem",
        "issue",
        "bad service"
    ]):
        return (
            "We are sorry for the inconvenience. "
            "Please use our Feedback section "
            "to share your complaint."
        )

    # ---------------------------------
    # THANK YOU
    # ---------------------------------

    if any(word in message for word in [
        "thank you", "thanks", "thank"
    ]):
        return (
            "You're welcome! Thank you for choosing "
            "DineVerse. Have a wonderful day!"
        )

    # ---------------------------------
    # DEFAULT RESPONSE
    # ---------------------------------

    return (
        "Thank you for contacting DineVerse! "
        "I can help you with our menu, food prices, "
        "delivery, restaurant timings, orders "
        "and reservations."
    )