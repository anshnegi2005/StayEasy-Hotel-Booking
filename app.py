import base64
import re
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from database.database import insert, fetch_record, cancel_booking, delete_all

st.set_page_config(page_title="StayEasy | Hotel Booking", page_icon="🏨", layout="wide")

columns = [
    "booking_id", "customer_name", "phone", "city", "destination",
    "room_no", "room_type", "check_in", "check_out",
    "price_per_night", "total_amount", "status"
]

rooms = {
    101: "Standard", 102: "Standard", 103: "Standard",
    201: "Deluxe", 202: "Deluxe", 203: "Deluxe",
    301: "Suite", 302: "Suite"
}

prices = {
    "Manali":    {"Standard": 1800, "Deluxe": 2800, "Suite": 5000},
    "Shimla":    {"Standard": 1600, "Deluxe": 2600, "Suite": 4600},
    "Goa":       {"Standard": 2500, "Deluxe": 4000, "Suite": 7000},
    "Rishikesh": {"Standard": 1200, "Deluxe": 2000, "Suite": 3800},
    "Jaipur":    {"Standard": 1500, "Deluxe": 2500, "Suite": 4500},
    "Udaipur":   {"Standard": 2200, "Deluxe": 3500, "Suite": 6500},
}
destinations = list(prices)

DATA_PATH = Path("data/bookings.csv")
DATA_PATH.parent.mkdir(parents=True, exist_ok=True)


def load_data():
    return pd.DataFrame(fetch_record(), columns=columns)


def save_csv():
    load_data().to_csv(DATA_PATH, index=False)


def booked_rooms(df, destination, check_in, check_out):
    clash = df[
        (df["status"] == "Booked")
        & (df["destination"] == destination)
        & (df["check_in"] < check_out)
        & (df["check_out"] > check_in)
    ]
    return set(clash["room_no"])


def occupied_count(df, day):
    next_day = day + timedelta(days=1)
    return sum(len(booked_rooms(df, d, day, next_day)) for d in destinations)


windows = "".join(
    f'<rect x="{x}" y="{y}" width="16" height="22" rx="8" fill="{"#FFD58A" if (x + y) % 3 else "#2C5A60"}"/>'
    for x in range(868, 1070, 34) for y in (112, 150, 188)
)
scene = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260" preserveAspectRatio="xMaxYMax slice">'
    '<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#0B2B33"/><stop offset=".65" stop-color="#1F5A62"/>'
    '<stop offset="1" stop-color="#D9985F"/></linearGradient></defs>'
    '<rect width="1200" height="260" fill="url(#s)"/>'
    '<circle cx="760" cy="62" r="24" fill="#FBE9C4"/>'
    '<path d="M0 260 L250 120 L420 200 L640 90 L860 205 L1040 80 L1200 170 V260Z" fill="#174A50"/>'
    '<path d="M0 260 L180 190 L390 240 L600 165 L820 245 L1200 185 V260Z" fill="#0F363D"/>'
    '<path d="M840 96 L966 48 L1092 96Z" fill="#C8963E"/>'
    '<rect x="852" y="96" width="228" height="164" fill="#08222A"/>'
    f'{windows}'
    '<path d="M946 260 v-26 a20 20 0 0 1 40 0 v26Z" fill="#FFD58A"/>'
    '</svg>'
)
scene_url = "data:image/svg+xml;base64," + base64.b64encode(scene.encode()).decode()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@400;500;600;700&display=swap');

.stApp {background: #F2F5F4; color: #142B30; font-family: 'Manrope', sans-serif;}
.stApp p, .stApp label, .stApp input, .stApp button {font-family: 'Manrope', sans-serif;}
header[data-testid="stHeader"] {background: transparent;}
.block-container {padding-top: 2.5rem; max-width: 1200px;}
.stApp h2, .stApp h3 {font-family: 'Marcellus', serif; color: #0F363D;}

.hero {background: url("SCENE") right bottom / cover; border-radius: 22px; min-height: 230px;
    padding: 2.2rem 2.4rem; margin-bottom: 1.6rem; box-shadow: 0 18px 40px -20px rgba(8,34,42,.6);}
.hero h1 {font-family: 'Marcellus', serif; color: #FFFFFF; font-size: 2.7rem; font-weight: 400; margin: 0; padding: 0;}
.stApp .hero p {color: #D5E8E6; margin-top: .5rem; max-width: 26rem;
    text-shadow: 0 1px 6px #08222A;}

section[data-testid="stSidebar"] {background: linear-gradient(180deg, #08222A, #12434A);}
section[data-testid="stSidebar"] * {color: #EAF3F2;}
.brand {font-family: 'Marcellus', serif; font-size: 1.9rem; padding-bottom: 1rem;
    border-bottom: 1px solid #C8963E; margin-bottom: .6rem;}
section[data-testid="stSidebar"] div[role="radiogroup"] label {width: 100%; padding: .65rem .9rem;
    border-radius: 10px; margin-bottom: .25rem; transition: background .2s;}
section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {display: none;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {background: rgba(255,255,255,.08);}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {background: #C8963E;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) * {color: #08222A; font-weight: 700;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:focus-visible) {outline: 2px solid #FFD58A;}

div[data-testid="stMetric"] {background: #FFFFFF; padding: 1.1rem 1.3rem; border-radius: 16px;
    border: 1px solid #DCE6E4; border-top: 4px solid #C8963E; box-shadow: 0 10px 24px -18px rgba(8,34,42,.45);}
div[data-testid="stMetric"] * {color: #0F363D;}
div[data-testid="stMetricValue"] {font-family: 'Marcellus', serif;}

.stApp [data-testid="stWidgetLabel"] p, .stApp [data-testid="stCheckbox"] p {color: #142B30; font-weight: 600;}
.stApp div[data-baseweb="input"], .stApp div[data-baseweb="base-input"], .stApp div[data-baseweb="select"] > div {
    background: #FFFFFF; border-color: #C9D8D5; border-radius: 10px;}
.stApp div[data-baseweb="input"] input, .stApp div[data-baseweb="select"] * {color: #142B30; -webkit-text-fill-color: #142B30;}

.stApp .stButton button, .stApp .stDownloadButton button {background: #0F4C55; border: none;
    border-radius: 10px; padding: .65rem 1.6rem; box-shadow: 0 10px 20px -12px rgba(15,76,85,.9);
    transition: background .2s, transform .15s;}
.stApp .stButton button *, .stApp .stDownloadButton button * {color: #FFFFFF; font-weight: 700;}
.stApp .stButton button:hover, .stApp .stDownloadButton button:hover {background: #A87A2C; transform: translateY(-1px);}
.stApp .stButton button:disabled {background: #B7C5C3; box-shadow: none; transform: none;}

div[data-testid="stDataFrame"] {background: #FFFFFF; border-radius: 14px; overflow: hidden;
    box-shadow: 0 10px 24px -18px rgba(8,34,42,.5);}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.stPlotlyChart),
div[data-testid="stLayoutWrapper"] > div[data-testid="stVerticalBlock"]:has(.stPlotlyChart) {
    background: #FFFFFF; border-radius: 16px; border-color: #DCE6E4;}

@media (max-width: 640px) {.hero {padding: 1.4rem;} .hero h1 {font-size: 2rem;}}
@media (prefers-reduced-motion: reduce) {.stApp * {transition: none !important;}}
</style>
""".replace("SCENE", scene_url), unsafe_allow_html=True)


def hero(title, text):
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{text}</p></div>', unsafe_allow_html=True)


st.sidebar.markdown('<div class="brand">🏨 StayEasy</div>', unsafe_allow_html=True)
menu = st.sidebar.radio("Navigation", ["Dashboard", "New Booking", "View Bookings", "Analysis"])

df = load_data()
active = df[df["status"] == "Booked"]
total_rooms = len(rooms) * len(destinations)

if menu == "Dashboard":
    hero("📊 Dashboard", "Aaj ke rooms, bookings aur revenue ek nazar mein.")
    occupied = occupied_count(df, date.today())
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Revenue", f"₹{active['total_amount'].sum():,}")
    c2.metric("Active Bookings", len(active))
    c3.metric("Occupied Today", occupied)
    c4.metric("Free Today", total_rooms - occupied)
    st.subheader("Recent Bookings")
    st.dataframe(df.tail(5).iloc[::-1], hide_index=True, use_container_width=True)

if menu == "New Booking":
    hero("📝 New Booking", "Guest ki details bharo, dates chuno aur room book karo.")

    c1, c2 = st.columns(2)
    name = c1.text_input("Customer Name")
    phone = c2.text_input("Phone Number", max_chars=10)

    c1, c2 = st.columns(2)
    city = c1.text_input("City (aap kaha se ho)")
    destination = c2.selectbox("Destination", destinations)

    today = date.today()
    d1, d2 = st.columns(2)
    check_in = d1.date_input("Check-in", value=today, min_value=today)
    next_day = check_in + timedelta(days=1)
    check_out = d2.date_input("Check-out", value=next_day, min_value=next_day)

    taken = booked_rooms(df, destination, check_in, check_out)
    free = [r for r in rooms if r not in taken]
    if not free:
        st.warning("In dates par koi room khali nahi hai")
        st.stop()

    room_no = st.selectbox(
        "Available Rooms", free,
        format_func=lambda r: f"{r} - {rooms[r]} (₹{prices[destination][rooms[r]]:,}/night)"
    )
    room_type = rooms[room_no]
    price = prices[destination][room_type]
    nights = (check_out - check_in).days
    total = price * nights

    b1, b2, b3 = st.columns(3)
    b1.metric("Nights", nights)
    b2.metric("Price per Night", f"₹{price:,}")
    b3.metric("Total Amount", f"₹{total:,}")

    if st.button("Book Room"):
        clean_name = " ".join(name.split())
        if len(clean_name) < 3 or not clean_name.replace(" ", "").isalpha():
            st.error("Please enter a valid customer name")
        elif not re.fullmatch(r"[6-9][0-9]{9}", phone):
            st.error("Valid 10 digit mobile number daalo (6-9 se shuru)")
        elif room_no in booked_rooms(load_data(), destination, check_in, check_out):
            st.error("Ye room abhi book ho chuka hai")
        else:
            insert((clean_name, phone, city.strip().title(), destination, room_no,
                    room_type, check_in, check_out, price, total))
            save_csv()
            st.success(f"{destination} mein Room {room_no} booked!, Total: ₹{total:,}")

if menu == "View Bookings":
    hero("📋 All Bookings", "Saari bookings dekho, download karo ya cancel karo.")
    st.dataframe(df, hide_index=True, use_container_width=True)
    st.download_button("⬇️ Download CSV", df.to_csv(index=False), "bookings.csv", "text/csv")

    st.subheader("Cancel Booking")
    if active.empty:
        st.info("Cancel karne ke liye koi active booking nahi hai")
    else:
        booking_id = st.selectbox("Booking ID", active["booking_id"].tolist())
        if st.button("Cancel Booking"):
            cancel_booking(int(booking_id))
            save_csv()
            st.rerun()

    st.subheader("Delete All Data")
    st.warning("Saari bookings hamesha ke liye delete ho jayengi.")

    def delete_everything():
        delete_all()
        save_csv()
        st.session_state["confirm_delete"] = False

    confirm = st.checkbox("Haan, mujhe saara data delete karna hai", key="confirm_delete")
    st.button("🗑️ Delete All Data", on_click=delete_everything, disabled=not confirm)

if menu == "Analysis":
    hero("📈 Analysis", "Revenue, destinations aur occupancy ka poora hisaab.")
    if active.empty:
        st.info("Abhi koi data nahi hai")
        st.stop()

    colors = ["#0F4C55", "#C8963E", "#5BA89A"]

    def show(title, fig):
        fig.update_layout(height=360, margin=dict(l=10, r=10, t=20, b=10),
                          paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          font=dict(family="Manrope, sans-serif", color="#142B30"))
        fig.update_xaxes(gridcolor="#E3ECEA")
        fig.update_yaxes(gridcolor="#E3ECEA")
        with st.container(border=True):
            st.subheader(title)
            st.plotly_chart(fig, use_container_width=True, theme=None)

    revenue = active["total_amount"].sum()
    k1, k2, k3 = st.columns(3)
    k1.metric("Total Revenue", f"₹{revenue:,}")
    k2.metric("Average Booking", f"₹{active['total_amount'].mean():,.0f}")
    k3.metric("Top Destination", active.groupby("destination")["total_amount"].sum().idxmax())

    left, right = st.columns(2)
    with left:
        type_data = active.groupby("room_type", as_index=False)["total_amount"].sum()
        show("Revenue by Room Type", px.pie(type_data, names="room_type", values="total_amount",
                                            hole=0.65, color_discrete_sequence=colors))
    with right:
        dest_data = active["destination"].value_counts().rename_axis("destination").reset_index(name="count")
        show("Bookings by Destination", px.bar(dest_data, x="destination", y="count", text="count",
                                               color_discrete_sequence=colors))

    rev_data = active.groupby("destination", as_index=False)["total_amount"].sum()
    show("Revenue by Destination", px.bar(rev_data, x="destination", y="total_amount",
                                          color_discrete_sequence=colors))

    daily = active.groupby("check_in", as_index=False)["total_amount"].sum()
    show("Revenue by Check-in Date", px.area(daily, x="check_in", y="total_amount", markers=True,
                                             color_discrete_sequence=colors))

    timeline = active.assign(
        room=active["destination"] + " - " + active["room_no"].astype(str),
        start=pd.to_datetime(active["check_in"]),
        end=pd.to_datetime(active["check_out"])
    )
    fig = px.timeline(timeline, x_start="start", x_end="end", y="room", color="room_type",
                      hover_data=["customer_name"], color_discrete_sequence=colors)
    fig.update_yaxes(categoryorder="category descending")
    show("Room Booking Timeline", fig)

    days = [date.today() + timedelta(days=i) for i in range(14)]
    labels = [d.strftime("%d %b") for d in days]
    booked = [occupied_count(df, d) for d in days]
    occupancy = [b / total_rooms * 100 for b in booked]

    fig = px.bar(x=labels, y=occupancy, text=[f"{v:.0f}%" for v in occupancy],
                 color_discrete_sequence=colors)
    fig.update_traces(
        textposition="outside", cliponaxis=False,
        customdata=booked,
        hovertemplate=f"%{{x}}<br>Rooms: %{{customdata}}/{total_rooms}<br>Occupancy: %{{y:.1f}}%<extra></extra>"
    )

    axis_style = dict(showline=True, linewidth=2, linecolor="#142B30",
                      ticks="outside", tickcolor="#142B30",
                      tickfont=dict(size=13, color="#142B30"),
                      title_font=dict(size=15, color="#142B30"),
                      automargin=True)
    fig.update_xaxes(title_text="Date", type="category", tickangle=-45, **axis_style)

    top = min(100, max(10, max(occupancy) * 1.25))
    fig.update_yaxes(title_text="Occupancy (%)", range=[0, top], ticksuffix="%", **axis_style)
    show("Next 14 Days Occupancy", fig)
