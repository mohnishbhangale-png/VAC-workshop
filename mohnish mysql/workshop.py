import mysql.connector
conn = mysql.connector.connect( 
    host="localhost", 
    user="root", 
    password="root", 
    database="registration"

)
import streamlit as st

st.set_page_config(page_title="Hotel Room Booking", page_icon="🏨")

st.title("🏨 Hotel Room Booking")

name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone Number")

check_in = st.date_input("Check-in Date")
check_out = st.date_input("Check-out Date")

room = st.selectbox(
    "Select Room Type",
    ["Standard Room", "Deluxe Room", "Suite"]
)

guests = st.number_input("Number of Guests", min_value=1, max_value=10, value=1)

if st.button("Book Now"):
    st.success("✅ Booking Successful!")
    st.write("### Booking Details")
    st.write(f"**Name:** {name}")
    st.write(f"**Email:** {email}")
    st.write(f"**Phone:** {phone}")
    st.write(f"**Check-in:** {check_in}")
    st.write(f"**Check-out:** {check_out}")
    st.write(f"**Room:** {room}")
    st.write(f"**Guests:** {guests}")
conn.close()


