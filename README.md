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

## ⚙️ Installation & Setup

### 1. Install Required Software

Make sure the following software is installed:

- Python
- Git
- Visual Studio Code
- MySQL Server

### 2. Create a Project Folder

- Create a new folder on your Desktop.
- Name it `Projects`.

### 3. Open the Folder in VS Code

- Open Visual Studio Code.
- Click on **File → Open Folder**.
- Select the `Projects` folder.

### 4. Open VS Code Terminal

- Click on **Terminal → New Terminal**.
- A terminal will open at the bottom of VS Code.

### 5. Clone the Repository

Run this command in the VS Code terminal:

```bash
git clone https://github.com/anshnegi2005/StayEasy-Hotel-Booking.git
```

### 6. Navigate to the Project Directory

```bash
cd StayEasy-Hotel-Booking
```

### 7. Create a Virtual Environment

```bash
python -m venv venv
```

### 8. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 9. Install Dependencies

```bash
pip install -r requirements.txt
```

### 10. Configure MySQL Database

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

### 11. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

http://localhost:8501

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
