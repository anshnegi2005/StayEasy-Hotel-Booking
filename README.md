# 🏨 StayEasy – Hotel Booking Management System

StayEasy is a hotel booking management system built using Python, Streamlit, and MySQL. It allows users to manage hotel room reservations, track bookings, calculate revenue, and analyze hotel occupancy through an interactive dashboard.

## ✨ Features

- **Dashboard:** View total revenue, active bookings, occupied rooms, and available rooms.
- **New Booking:** Book hotel rooms by entering customer details and selecting destinations and dates.
- **Room Availability:** Automatically checks room availability based on booking dates.
- **Dynamic Pricing:** Calculates room prices according to destination, room type, and number of nights.
- **Booking Management:** View all bookings, download booking records as CSV, and cancel reservations.
- **Data Management:** Delete all booking records when required.
- **Analysis Dashboard:** Visualize revenue, room types, destination-wise bookings, and occupancy.
- **Booking Timeline:** View room reservations through an interactive timeline chart.
- **MySQL Integration:** Store and manage booking records using a MySQL database.

## 🛠️ Technologies Used

- Python
- Streamlit
- MySQL
- Pandas
- Plotly
- MySQL Connector

## 📂 Project Structure

```text
StayEasy-Hotel-Booking/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   ├── __init__.py
│   ├── database.py
│   └── config.py
│
└── data/
    └── bookings.csv
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/anshnegi2005/StayEasy-Hotel-Booking.git
```

### 2. Navigate to the Project Directory

```bash
cd StayEasy-Hotel-Booking
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL Database

Create a `config.py` file inside the `database` folder.

Add your MySQL connection details:

```python
CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD"
}
```

Replace `YOUR_MYSQL_PASSWORD` with your local MySQL password.

The application automatically creates the database and booking table when it connects to MySQL.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 🏨 Available Destinations

- Manali
- Shimla
- Goa
- Rishikesh
- Jaipur
- Udaipur

## 📊 Analysis & Visualization

StayEasy provides interactive visualizations for:

- Revenue by Room Type
- Bookings by Destination
- Revenue by Destination
- Revenue by Check-in Date
- Room Booking Timeline
- Next 14 Days Occupancy

## 🔐 Security

- MySQL credentials are stored separately in `database/config.py`.
- Database configuration files are excluded using `.gitignore`.
- Customer booking CSV files are excluded from Git tracking.

## 👨‍💻 Author

**Ansh Negi**

GitHub: [@anshnegi2005](https://github.com/anshnegi2005)

---

⭐ If you find this project useful, consider giving it a star!