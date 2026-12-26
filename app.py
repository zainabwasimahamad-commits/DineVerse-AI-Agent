import csv
import json
from datetime import datetime
from pathlib import Path

import streamlit as st
from agent import dinebot_response


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DineVerse | Luxury Dining",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = Path(__file__).parent

with open(BASE / "knowledge_base.json", encoding="utf-8") as f:
    data = json.load(f)

restaurant = data["restaurant"]
menu = data["menu"]


# ==========================================
# NAVIGATION CALLBACKS
# ==========================================

def go_to_menu():
    st.session_state.navigation = "Explore Menu"


def go_to_order():
    st.session_state.navigation = "Place Order"


def go_to_reservations():
    st.session_state.navigation = "Reservations"


# ==========================================
# FOOD EMOJIS
# ==========================================

def get_food_emoji(item):

    name = item["name"].lower()
    category = item["category"].lower()

    if "soup" in name:
        return "🍲"
    elif "spring roll" in name:
        return "🥟"
    elif "biryani" in name:
        return "🍛"
    elif "karahi" in name:
        return "🥘"
    elif "burger" in name:
        return "🍔"
    elif "pasta" in name or "alfredo" in name:
        return "🍝"
    elif "chicken" in name or "tikka" in name:
        return "🍗"
    elif "kebab" in name or "boti" in name:
        return "🍢"
    elif "naan" in name or "roti" in name:
        return "🫓"
    elif "fish" in name:
        return "🐟"
    elif "gulab" in name:
        return "🍩"
    elif "kheer" in name:
        return "🍮"
    elif "brownie" in name:
        return "🍫"
    elif "lassi" in name:
        return "🥛"
    elif "drink" in name or "margarita" in name:
        return "🥤"
    elif "water" in name:
        return "💧"
    elif "dessert" in category:
        return "🍰"
    elif "vegetable" in name or "daal" in name:
        return "🥗"

    return "🍽️"


# ==========================================
# CSV SAVE FUNCTION
# ==========================================

def save_row(filename, headers, row):

    path = BASE / filename

    needs_header = (
        not path.exists()
        or path.stat().st_size == 0
    )

    with open(path, "a", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        if needs_header:
            writer.writerow(headers)

        writer.writerow(row)


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ==========================================
# PREMIUM LUXURY DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');

:root {
    --gold: #D4AF37;
    --cream: #FFF9EE;
    --dark: #101A13;
}

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(ellipse at 80% 10%, rgba(30,85,61,0.38), transparent 42%),
        radial-gradient(ellipse at 10% 90%, rgba(139,103,38,0.16), transparent 40%),
        linear-gradient(135deg, #080C09, #14251B 55%, #080C09) !important;

    color: var(--cream) !important;
    font-family: 'Poppins', sans-serif !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* GENERAL TEXT */

.stApp p,
.stApp li,
.stApp label,
.stApp [data-testid="stMarkdownContainer"] p {
    color: var(--cream) !important;
    opacity: 1 !important;
}

/* HEADINGS */

.stApp h1,
.stApp h2,
.stApp h3 {
    color: #E5C45D !important;
    font-family: 'Playfair Display', serif !important;
}

.stApp h4,
.stApp h5,
.stApp h6 {
    color: #F5D77C !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #15392D, #080F0B) !important;
    border-right: 1px solid var(--gold) !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: var(--cream) !important;
}

[data-testid="stSidebar"] h1 {
    color: var(--gold) !important;
}

/* HEADER */

[data-testid="stHeader"] {
    background: rgba(8,12,9,0.9) !important;
}

/* HERO */

.hero {
    min-height: 390px;
    padding: 70px 45px;
    border-radius: 25px;
    border: 1px solid rgba(212,175,55,0.75);

    background:
        linear-gradient(90deg, rgba(0,0,0,0.93), rgba(0,0,0,0.45)),
        url("https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=1800&q=90")
        center/cover no-repeat;

    box-shadow: 0 15px 45px rgba(0,0,0,0.5);
}

.hero h1 {
    font-size: 65px !important;
    color: #F5D77C !important;
}

.hero p {
    color: #FFF7E8 !important;
    font-size: 18px;
}

.hero .tag {
    color: #D4AF37 !important;
    letter-spacing: 5px;
    font-size: 13px;
}

/* CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #202C24, #111914) !important;
    border: 1px solid rgba(212,175,55,0.42) !important;
    border-radius: 17px !important;
    padding: 12px !important;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
}

/* FORMS */

[data-testid="stForm"] {
    background: #1B2820 !important;
    border: 1px solid #B99A4A !important;
    border-radius: 20px !important;
    padding: 25px !important;
}

/* FORM LABELS */

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
[data-testid="stForm"] label,
[data-testid="stForm"] label *,
[data-testid="stWidgetLabel"] p {
    color: #F5D77C !important;
    -webkit-text-fill-color: #F5D77C !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* INPUTS */

.stApp input,
.stApp textarea {
    background: #FFF9EE !important;
    color: #17221A !important;
    -webkit-text-fill-color: #17221A !important;
    caret-color: #17221A !important;
    border-color: #D4AF37 !important;
    opacity: 1 !important;
}

[data-baseweb="input"],
[data-baseweb="textarea"] {
    background: #FFF9EE !important;
    border: 1px solid #D4AF37 !important;
    border-radius: 9px !important;
}

[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    background: #FFF9EE !important;
    color: #17221A !important;
    -webkit-text-fill-color: #17221A !important;
}

/* PLACEHOLDERS */

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #555555 !important;
    -webkit-text-fill-color: #555555 !important;
    opacity: 1 !important;
}

/* SELECT BOX */

[data-baseweb="select"] > div {
    background: #FFF9EE !important;
    border: 1px solid #D4AF37 !important;
}

[data-baseweb="select"] * {
    color: #17221A !important;
    -webkit-text-fill-color: #17221A !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="option"] {
    background: #FFF9EE !important;
    color: #17221A !important;
}

[data-baseweb="option"] * {
    color: #17221A !important;
}

/* DATE AND TIME */

[data-testid="stDateInput"] input,
[data-testid="stTimeInput"] input {
    background: #FFF9EE !important;
    color: #17221A !important;
    -webkit-text-fill-color: #17221A !important;
}

/* NUMBER INPUT */

[data-testid="stNumberInput"] button {
    background: #D4AF37 !important;
    color: #17221A !important;
}

/* BUTTONS */

.stButton button,
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(135deg, #D4AF37, #B58A2C) !important;
    color: #111111 !important;
    border: 1px solid #F3D77B !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

.stButton button *,
[data-testid="stFormSubmitButton"] button * {
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
}

.stButton button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: #F5D77C !important;
}

/* RADIO */

[data-testid="stRadio"] label,
[data-testid="stRadio"] label * {
    color: #FFF8E9 !important;
}

/* METRICS */

[data-testid="stMetric"] {
    background: #1B2820 !important;
    border: 1px solid #B99A4A !important;
    padding: 18px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"] * {
    color: #E5C45D !important;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: #1B2820 !important;
    border: 1px solid #A88B42 !important;
    border-radius: 15px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {
    color: #FFF9EE !important;
    -webkit-text-fill-color: #FFF9EE !important;
}

/* CHAT INPUT */

[data-testid="stChatInput"] {
    background: #FFF9EE !important;
    border: 1px solid #D4AF37 !important;
    border-radius: 12px !important;
}

[data-testid="stChatInput"] textarea {
    background: #FFF9EE !important;
    color: #17221A !important;
    -webkit-text-fill-color: #17221A !important;
}

/* ALL ALERTS */

[data-testid="stAlert"] {
    background: #FFF9EE !important;
    border: 2px solid #D4AF37 !important;
    border-radius: 14px !important;
}

[data-testid="stAlert"] * {
    color: #17221A !important;
    -webkit-text-fill-color: #17221A !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* CUSTOM SUCCESS CARD */

.success-card {
    background: #FFF9EE !important;
    color: #17221A !important;
    border: 2px solid #D4AF37 !important;
    border-radius: 14px !important;
    padding: 18px 22px !important;
    margin-top: 20px !important;
    font-size: 17px !important;
    font-weight: 700 !important;
}

.success-card * {
    color: #17221A !important;
    -webkit-text-fill-color: #17221A !important;
}

/* ERROR */

[data-testid="stAlert"][kind="error"] {
    background: #FFF0ED !important;
    border: 2px solid #B94A48 !important;
}

[data-testid="stAlert"][kind="error"] * {
    color: #7A1717 !important;
    -webkit-text-fill-color: #7A1717 !important;
}

/* WARNING */

[data-testid="stAlert"][kind="warning"] {
    background: #FFF5D9 !important;
    border: 2px solid #D4AF37 !important;
}

[data-testid="stAlert"][kind="warning"] * {
    color: #513B0B !important;
    -webkit-text-fill-color: #513B0B !important;
}

/* CAPTIONS */

[data-testid="stCaptionContainer"] * {
    color: #D9CBAE !important;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 25px;
    color: #D4AF37 !important;
}

.footer p {
    color: #FFF9EE !important;
}

hr {
    border-color: rgba(212,175,55,0.4) !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

pages = [
    "Home",
    "Explore Menu",
    "Place Order",
    "Reservations",
    "Feedback",
    "DineBot AI"
]

if "navigation" not in st.session_state:
    st.session_state.navigation = "Home"

with st.sidebar:

    st.title("🍽️ DineVerse")
    st.caption("LUXURY DINING EXPERIENCE")

    st.divider()

    page = st.radio(
        "EXPLORE",
        pages,
        key="navigation"
    )

    st.divider()

    st.caption("OPENING HOURS")
    st.write(restaurant["opening_hours"])

    st.divider()

    st.caption("📍 " + restaurant["address"])


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <p class="tag">WELCOME TO DINEVERSE</p>
        <h1>DineVerse</h1>
        <p>Where Every Meal Meets Intelligence.</p>
        <p>Discover exceptional taste in a luxurious atmosphere.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.button(
            "🍽️ EXPLORE MENU",
            use_container_width=True,
            on_click=go_to_menu
        )

    with col2:
        st.button(
            "🛎️ PLACE YOUR ORDER",
            use_container_width=True,
            on_click=go_to_order
        )

    with col3:
        st.button(
            "📅 BOOK A TABLE",
            use_container_width=True,
            on_click=go_to_reservations
        )

    st.write("")

    a, b, c = st.columns(3)

    a.metric("Menu Items", len(menu))
    b.metric("Delivery Time", restaurant["delivery_time"])
    c.metric("Opening Hours", restaurant["opening_hours"])

    st.divider()

    st.subheader("Welcome to DineVerse")

    st.write(
        "Enjoy delicious food, warm hospitality "
        "and an unforgettable dining experience."
    )

    st.info("📍 " + restaurant["address"])


# ==========================================
# EXPLORE MENU
# ==========================================

elif page == "Explore Menu":

    st.title("Our Exclusive Menu")
    st.caption("Discover your favourite dishes.")

    search = st.text_input("🔍 Search Your Favourite Food")

    categories = ["All"] + sorted({
        item["category"] for item in menu
    })

    category = st.selectbox(
        "Choose Food Category",
        categories
    )

    items = [
        item for item in menu
        if search.lower() in item["name"].lower()
        and (
            category == "All"
            or item["category"] == category
        )
    ]

    if not items:
        st.warning("No matching dishes found.")

    for start in range(0, len(items), 3):

        cols = st.columns(3)

        for col, item in zip(cols, items[start:start + 3]):

            with col:

                with st.container(border=True):

                    emoji = get_food_emoji(item)

                    left, right = st.columns([0.20, 0.80])

                    with left:
                        st.markdown(
                            f"<div style='font-size:34px;padding-top:10px'>{emoji}</div>",
                            unsafe_allow_html=True
                        )

                    with right:
                        st.subheader(item["name"])

                    st.write(item["description"])

                    st.markdown(
                        f"### 🟡 PKR {item['price']}"
                    )


# ==========================================
# PLACE ORDER
# ==========================================

elif page == "Place Order":

    st.title("Place Your Order")
    st.caption("Fresh food, delivered with care.")

    with st.form("order"):

        name = st.text_input("Customer Name")
        phone = st.text_input("Phone Number")

        food = st.selectbox(
            "Select Your Food",
            [item["name"] for item in menu]
        )

        qty = st.number_input(
            "Quantity",
            min_value=1,
            max_value=50,
            value=1
        )

        submitted = st.form_submit_button(
            "CONFIRM YOUR ORDER",
            use_container_width=True
        )

    if submitted:

        if not name.strip() or not phone.strip():

            st.error("Please enter your name and phone number.")

        else:

            item = next(
                item for item in menu
                if item["name"] == food
            )

            total = int(item["price"]) * int(qty)

            save_row(
                "orders.csv",
                [
                    "Date",
                    "Customer Name",
                    "Phone",
                    "Food",
                    "Quantity",
                    "Total"
                ],
                [
                    now(),
                    name,
                    phone,
                    food,
                    qty,
                    total
                ]
            )

            st.markdown(
                f"""
                <div class="success-card">
                    ✅ Your order has been saved!<br><br>
                    🍽️ Food: {food}<br>
                    🔢 Quantity: {qty}<br>
                    💰 Total Amount: PKR {total}
                </div>
                """,
                unsafe_allow_html=True
            )


# ==========================================
# RESERVATIONS
# ==========================================

elif page == "Reservations":

    st.title("Reserve Your Table")
    st.caption("Make your dining experience special.")

    with st.form("reservation"):

        name = st.text_input("Customer Name")
        phone = st.text_input("Phone Number")

        date = st.date_input(
            "Reservation Date",
            min_value=datetime.now().date()
        )

        time = st.time_input("Reservation Time")

        guests = st.number_input(
            "Number of Guests",
            min_value=1,
            max_value=20,
            value=2
        )

        submitted = st.form_submit_button(
            "BOOK YOUR TABLE",
            use_container_width=True
        )

    if submitted:

        if not name.strip() or not phone.strip():

            st.error("Please enter your name and phone number.")

        else:

            save_row(
                "reservations.csv",
                [
                    "Date",
                    "Customer Name",
                    "Phone",
                    "Reservation Date",
                    "Reservation Time",
                    "Guests"
                ],
                [
                    now(),
                    name,
                    phone,
                    str(date),
                    str(time),
                    guests
                ]
            )

            st.markdown(
                """
                <div class="success-card">
                    ✅ Your reservation request has been saved!
                    <br><br>
                    📅 We look forward to welcoming you.
                </div>
                """,
                unsafe_allow_html=True
            )


# ==========================================
# FEEDBACK
# ==========================================

elif page == "Feedback":

    st.title("Share Your Experience")
    st.caption("Your feedback matters to us.")

    with st.form("feedback"):

        name = st.text_input("Your Name")
        phone = st.text_input("Phone Number")

        feedback = st.text_area(
            "Tell Us About Your Experience",
            height=150
        )

        submitted = st.form_submit_button(
            "SUBMIT FEEDBACK",
            use_container_width=True
        )

    if submitted:

        if not name.strip() or not feedback.strip():

            st.error("Please enter your name and feedback.")

        else:

            save_row(
                "complaints.csv",
                [
                    "Date",
                    "Name",
                    "Phone",
                    "Feedback"
                ],
                [
                    now(),
                    name,
                    phone,
                    feedback
                ]
            )

            st.markdown(
                """
                <div class="success-card">
                    ✅ Thank you! Your feedback has been saved.
                </div>
                """,
                unsafe_allow_html=True
            )


# ==========================================
# DINEBOT AI
# ==========================================

elif page == "DineBot AI":

    st.title("🤖 DineBot AI")

    st.caption(
        "YOUR PERSONAL DINEVERSE DINING ASSISTANT"
    )

    st.markdown("""
    <div style="
        background:linear-gradient(135deg,#1B3023,#101A13);
        border:1px solid #D4AF37;
        border-radius:18px;
        padding:22px;
        margin-bottom:20px;
    ">
        <h3 style="color:#F5D77C !important;">
            Welcome to DineBot!
        </h3>
        <p style="color:#FFF9EE !important;">
            Ask me about our menu, food prices, delivery,
            restaurant timings, orders and reservations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for chat in st.session_state.chat_history:

        with st.chat_message(chat["role"]):
            st.markdown(chat["content"])

    user_message = st.chat_input(
        "Ask DineBot anything..."
    )

    if user_message:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_message
        })

        try:

            response = dinebot_response(user_message)

        except Exception:

            response = (
                "Sorry! Something went wrong. "
                "Please try again."
            )

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()

    if st.button("🗑️ Clear Chat"):

        st.session_state.chat_history = []
        st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <hr>
    <h3>DineVerse</h3>
    <p>Where Every Meal Meets Intelligence.</p>
    <p>© 2026 DineVerse | Karachi, Pakistan</p>
</div>
""", unsafe_allow_html=True)