# 🚀 Smart Institutional Complaint System

A full-stack, Model-View-Controller (MVC) web application designed to streamline institutional issue reporting. This system replaces manual tracking with a centralized, real-time database and features automated, keyword-based ticket routing.

## ✨ Key Features

* **🧠 Smart Auto-Routing:** An intelligent backend algorithm that parses incoming submission text for keywords (e.g., "wifi", "water") and dynamically categorizes tickets to the appropriate department (IT, Facilities) with zero manual intervention.
* **🔒 Secure Admin Dashboard:** Utilizes Flask session-based authentication to manage the complete CRUD lifecycle of support tickets, including status tracking and one-click resolution toggling.
* **🎨 Modern UI/UX:** Features a responsive, "Emerald Glassmorphism" design with a persistent Light/Dark Mode toggle powered by vanilla JavaScript and browser LocalStorage.

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **Database:** SQLite, SQLAlchemy (ORM)
* **Frontend:** HTML5, CSS3 (Modern Flexbox/Glassmorphism), Vanilla JavaScript
* **Architecture:** MVC (Model-View-Controller), RESTful routing

## ⚙️ Local Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/snehaljadhav7317/smart-complaint-system.git](https://github.com/snehaljadhav7317/smart-complaint-system.git)
   cd smart-complaint-system
    ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```
3. **Install dependencies:**
   ```bash
   pip install Flask Flask-SQLAlchemy
   ```
4.**Run the app:**
   ```bash
   python app.py
   ```

## 🔐 Admin Access
To access the dashboard, navigate to `/login`.
* **Username:** `admin`
* **Password:** `password123`

