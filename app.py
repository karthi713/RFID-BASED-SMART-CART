import streamlit as st
import requests
import json
from datetime import datetime
from collections import defaultdict
from streamlit_autorefresh import st_autorefresh

# Page config for mobile responsiveness
st.set_page_config(
    page_title="ID Scanner - Billing",
    page_icon="🛒",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Auto-refresh every 5 seconds
count = st_autorefresh(interval=5000, key="datarefresh")

# ThingSpeak configuration
CHANNEL_ID = "3312720"
READ_API_KEY = "0A82TBXNFMXURVHQ"
THINGSPEAK_URL = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json"

# Product Mapping - ID to Product Details
PRODUCT_MAP = {
    "1": {"name": "Chocolate", "price": 5},
    "2": {"name": "Milk", "price": 40},
    "3": {"name": "Bread", "price": 25},
    "4": {"name": "Biscuit", "price": 20}
}

# Initialize session state for cart
if 'cart' not in st.session_state:
    st.session_state.cart = defaultdict(int)
    st.session_state.last_processed_timestamp = None

# Custom CSS for better mobile experience
st.markdown("""
    <style>
    .main {
        max-width: 500px;
        margin: 0 auto;
        padding: 20px;
    }
    .title {
        text-align: center;
        color: #1f77b4;
        margin-bottom: 30px;
    }
    .data-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
        border-left: 4px solid #1f77b4;
    }
    .id-display {
        font-size: 24px;
        font-weight: bold;
        color: #1f77b4;
        word-break: break-word;
    }
    .timestamp {
        font-size: 12px;
        color: #666;
        margin-top: 10px;
    }
    .bill-table {
        width: 100%;
        border-collapse: collapse;
        margin: 15px 0;
        font-size: 14px;
    }
    .bill-table th, .bill-table td {
        padding: 10px;
        text-align: left;
        border-bottom: 1px solid #ddd;
    }
    .bill-table th {
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
    }
    .bill-total {
        font-size: 20px;
        font-weight: bold;
        color: #1f77b4;
        text-align: right;
        padding: 15px 10px;
        border-top: 2px solid #1f77b4;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .product-name {
        font-weight: 600;
        color: #333;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='title'>🛒 Smart Billing System</h1>", unsafe_allow_html=True)

# Fetch data from ThingSpeak
def fetch_latest_id():
    try:
        params = {
            'api_key': READ_API_KEY,
            'results': 1  # Get only the latest entry
        }
        response = requests.get(THINGSPEAK_URL, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if 'feeds' and len(data['feeds']) > 0:
            feed = data['feeds'][0]
            # Get field1 (the scanned ID) and sanitize it
            scanned_id = feed.get('field1', 'No data yet')
            # Convert to string and strip whitespace
            if scanned_id and scanned_id != 'No data yet':
                scanned_id = str(scanned_id).strip()
            timestamp = feed.get('created_at', 'Unknown')
            return scanned_id, timestamp
        else:
            return None, None
            
    except requests.exceptions.RequestException as e:
        st.error(f"Error connecting to ThingSpeak: {str(e)}")
        return None, None
    except json.JSONDecodeError:
        st.error("Error parsing response from ThingSpeak")
        return None, None

# Function to add item to cart
def add_to_cart(product_id):
    if product_id in PRODUCT_MAP:
        product = PRODUCT_MAP[product_id]
        st.session_state.cart[product_id] += 1
        return True
    return False

# Function to calculate bill totals
def calculate_bill():
    bill_items = []
    total_amount = 0
    
    for product_id, quantity in st.session_state.cart.items():
        if product_id in PRODUCT_MAP:
            product = PRODUCT_MAP[product_id]
            price = product['price']
            item_total = quantity * price
            total_amount += item_total
            bill_items.append({
                'name': product['name'],
                'qty': quantity,
                'price': price,
                'total': item_total
            })
    
    return bill_items, total_amount

# Fetch latest scan from ThingSpeak
scanned_id, scan_time = fetch_latest_id()

# Auto-add to cart if scan is new (different timestamp)
if scanned_id and scan_time != st.session_state.last_processed_timestamp:
    if scanned_id in PRODUCT_MAP:
        st.session_state.cart[scanned_id] += 1
        st.session_state.last_processed_timestamp = scan_time
        st.toast(f"✅ Added {PRODUCT_MAP[scanned_id]['name']}!", icon="✅")

# Display scanned ID section
st.markdown(f"### 📍 Last Scan: {scanned_id if scanned_id else 'None'}")
if scan_time:
    st.caption(f"Scan Time: {scan_time}")

# Control buttons
col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    if st.button("🔄 Refresh", use_container_width=True):
        st.rerun()

with col2:
    if st.button("🗑️ Clear", use_container_width=True):
        st.session_state.cart = defaultdict(int)
        st.session_state.last_processed_timestamp = None
        st.rerun()

with col3:
    if st.button("ℹ️ Info", use_container_width=True):
        st.info(f"Channel ID: {CHANNEL_ID}\n\nProducts:\n- Chocolate: ₹5\n- Milk: ₹40\n- Bread: ₹25\n- Biscuit: ₹20")

# Display BILL
st.markdown("### 📋 Bill")

bill_items, total = calculate_bill()

if bill_items:
    # Display bill as a clean dataframe table
    import pandas as pd
    
    bill_data = [
        {
            'Item': item['name'],
            'Qty': item['qty'],
            'Price': f"₹{item['price']}",
            'Total': f"₹{item['total']}"
        }
        for item in bill_items
    ]
    
    df = pd.DataFrame(bill_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Display total
    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Items", sum(item['qty'] for item in bill_items))
    with col2:
        st.metric("Total Amount", f"₹{total}")
else:
    st.markdown(
        """
        <div class='data-box'>
            <p style='color: #999; text-align: center;'>Cart is empty</p>
            <p style='color: #999; text-align: center; font-size: 12px;'>Scan products to add to cart</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

# Footer
st.markdown(
    """
    <div style='text-align: center; color: #999; font-size: 12px; margin-top: 20px;'>
        <p>🛒 Smart Billing System • Powered by Streamlit & ThingSpeak</p>
    </div>
    """,
    unsafe_allow_html=True
)
