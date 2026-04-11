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
<img width="1366" height="768" alt="Screenshot (471)" src="https://github.com/user-attachments/assets/bb38ac7b-03c0-45a4-8e99-1bc98ffd887b" />
<img width="1366" height="768" alt="Screenshot (472)" src="https://github.com/user-attachments/assets/3b277c49-5c38-41ac-883f-df00419fbbf8" />
<img width="1366" height="768" alt="Screenshot (473)" src="https://github.com/user-attachments/assets/c0292ae4-c1be-45ae-9f55-24dfd2c23942" />
<img width="1366" height="768" alt="Screenshot (474)" src="https://github.com/user-attachments/assets/de8ab3e1-a619-4e95-a403-fb584865da2a" />

<img width="1366" height="768" alt="Screenshot (475)" src="https://github.com/user-attachments/assets/bf2be900-a543-4054-8928-b809be1f3409" />



