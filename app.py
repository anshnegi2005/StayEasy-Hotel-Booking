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

    data = active.assign(
        total_amount=pd.to_numeric(active["total_amount"]),
        start=pd.to_datetime(active["check_in"]),
        end=pd.to_datetime(active["check_out"]),
    )

    # Har destination ka apna fixed colour, saare graphs mein same
    dest_colors = {
        "Manali": "#2563EB", "Shimla": "#7C3AED", "Goa": "#F97316",
        "Rishikesh": "#16A34A", "Jaipur": "#DB2777", "Udaipur": "#0891B2",
    }
    type_colors = {"Standard": "#0F4C55", "Deluxe": "#C8963E", "Suite": "#B4442F"}

    axis_style = dict(showline=True, linewidth=2, linecolor="#142B30",
                      ticks="outside", tickcolor="#142B30",
                      tickfont=dict(size=13, color="#142B30"),
                      title_font=dict(size=16, color="#142B30"),
                      title_standoff=18, gridcolor="#E3ECEA",
                      zeroline=False, automargin=True)

    def show(title, fig, x_title=None, y_title=None, height=460):
        # Fixed margins taaki axis ke naam kabhi na katein
        fig.update_layout(
            height=height, margin=dict(l=90, r=30, t=60, b=110),
            paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF",
            font=dict(family="Manrope, sans-serif", size=13, color="#142B30"),
            legend=dict(orientation="h", y=1.02, yanchor="bottom", title_text=""),
            hoverlabel=dict(bgcolor="#142B30", font=dict(color="#FFFFFF", size=13)),
            bargap=0.35)
        if x_title:
            fig.update_xaxes(title_text=f"<b>{x_title}</b>", **axis_style)
        if y_title:
            fig.update_yaxes(title_text=f"<b>{y_title}</b>", **axis_style)
        # Rounded bars (Plotly 5.19+ mein chalta hai)
        try:
            fig.update_layout(barcornerradius=8)
        except ValueError:
            pass
        with st.container(border=True):
            st.subheader(title)
            st.plotly_chart(fig, use_container_width=True, theme=None,
                            config={"displayModeBar": False})

    revenue = data["total_amount"].sum()
    dest_data = data.groupby("destination", as_index=False).agg(
        count=("booking_id", "count"), revenue=("total_amount", "sum"))

    k1, k2, k3 = st.columns(3)
    k1.metric("Total Revenue", f"₹{revenue:,.0f}")
    k2.metric("Average Booking", f"₹{data['total_amount'].mean():,.0f}")
    k3.metric("Top Destination", dest_data.loc[dest_data["revenue"].idxmax(), "destination"])

    left, right = st.columns(2)
    with left:
        type_data = data.groupby("room_type", as_index=False)["total_amount"].sum()
        fig = px.pie(type_data, names="room_type", values="total_amount", hole=0.62,
                     color="room_type", color_discrete_map=type_colors)
        fig.update_traces(textinfo="percent", textfont=dict(size=14, color="#FFFFFF"),
                          marker=dict(line=dict(color="#FFFFFF", width=3)),
                          hovertemplate="%{label}<br>₹%{value:,.0f}<extra></extra>")
        fig.add_annotation(text=f"Total<br><b>₹{revenue:,.0f}</b>", x=0.5, y=0.5,
                           showarrow=False, font=dict(size=16))
        show("Revenue by Room Type", fig)
    with right:
        fig = px.bar(dest_data, x="destination", y="count", text="count",
                     color="destination", color_discrete_map=dest_colors)
        fig.update_traces(textposition="outside", cliponaxis=False,
                          hovertemplate="%{x}<br>Bookings: %{y}<extra></extra>")
        top = dest_data["count"].max()
        fig.update_yaxes(range=[0, top * 1.2], dtick=1 if top <= 10 else None)
        fig.update_layout(showlegend=False)
        show("Bookings by Destination", fig, "Destination", "Number of Bookings")

    ranked = dest_data.sort_values("revenue", ascending=False)
    fig = px.bar(ranked, x="destination", y="revenue", text="revenue",
                 color="destination", color_discrete_map=dest_colors)
    fig.update_traces(texttemplate="<b>₹%{y:,.0f}</b>", textposition="outside",
                      cliponaxis=False,
                      hovertemplate="%{x}<br>₹%{y:,.0f}<extra></extra>")
    fig.update_yaxes(range=[0, ranked["revenue"].max() * 1.2],
                     tickprefix="₹", tickformat=",.0f")
    fig.update_layout(showlegend=False)
    show("Revenue by Destination", fig, "Destination", "Revenue (₹)")

    daily = data.groupby(["start", "destination"], as_index=False)["total_amount"].sum()
    daily = daily.sort_values("start")
    daily["date"] = daily["start"].dt.strftime("%d %b %Y")
    fig = px.bar(daily, x="date", y="total_amount", color="destination",
                 color_discrete_map=dest_colors)
    fig.update_traces(hovertemplate="%{x}<br>₹%{y:,.0f}")
    fig.update_xaxes(type="category", categoryorder="array",
                     categoryarray=daily["date"].unique(), tickangle=-45)
    fig.update_yaxes(tickprefix="₹", tickformat=",.0f", rangemode="tozero")
    show("Revenue by Check-in Date", fig, "Check-in Date", "Revenue (₹)")

    timeline = data.assign(room=data["destination"] + " - " + data["room_no"].astype(str))
    fig = px.timeline(timeline, x_start="start", x_end="end", y="room", color="destination",
                      hover_data=["customer_name", "room_type"],
                      color_discrete_map=dest_colors)
    fig.update_yaxes(categoryorder="category descending")
    span = (timeline["end"].max() - timeline["start"].min()).days
    fig.update_xaxes(tickformat="%d %b", tickangle=-45, showgrid=True,
                     dtick=86400000 if span <= 15 else None)
    show("Room Booking Timeline", fig, "Date", "Room",
         height=max(460, 34 * timeline["room"].nunique() + 200))

    days = [date.today() + timedelta(days=i) for i in range(14)]
    labels = [d.strftime("%d %b") for d in days]
    occ = pd.DataFrame([
        {"date": d.strftime("%d %b"), "destination": name,
         "rooms": len(booked_rooms(df, name, d, d + timedelta(days=1)))}
        for d in days for name in destinations
    ])
    occ["occupancy"] = occ["rooms"] / total_rooms * 100
    totals = occ.groupby("date")["occupancy"].sum().reindex(labels)

    fig = px.bar(occ, x="date", y="occupancy", color="destination",
                 color_discrete_map=dest_colors, hover_data={"rooms": True, "occupancy": ":.1f"})
    for label, value in totals.items():
        fig.add_annotation(x=label, y=value, text=f"<b>{value:.0f}%</b>",
                           showarrow=False, yshift=12)
    fig.update_xaxes(type="category", categoryorder="array", categoryarray=labels, tickangle=-45)
    top = min(105, max(10, totals.max() * 1.25))
    fig.update_yaxes(range=[0, top], ticksuffix="%")
    show("Next 14 Days Occupancy", fig, "Date", "Occupancy (%)")
