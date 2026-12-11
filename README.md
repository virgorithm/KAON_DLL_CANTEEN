# 🍽️ KAON — DLL Canteen
### Canteen Pre-Ordering and Digital Menu System

<p align="center">
  <strong>A smarter and more convenient way to order food on campus.</strong>
  <br>
  Developed for Dalubhasaan ng Lungsod ng Lucena
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Academic%20Project-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Platform-Web%20Application-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Development-orange?style=for-the-badge" />
</p>

---

## 📖 About the Project

**KAON – DLL Canteen** is a mobile-first web-based application designed to improve the campus food ordering experience at Dalubhasaan ng Lungsod ng Lucena.

The system provides students with access to a digital menu and a convenient pre-ordering process, helping make food ordering more organized and accessible.

## ✨ Key Features

- **Digital Menu** – Browse available food and beverage items.
- **Food Pre-Ordering** – Place orders in advance.
- **Mobile-Friendly Interface** – Access the system using mobile devices and computers.
- **Convenient Ordering Experience** – Simplifies the campus food ordering process.

## 🛠️ Technologies Used

- Frontend: JavaScript / Node.js tooling
- Backend: Python / Django
- Database: Project-configured database

## 🚀 Installation and Setup

### Prerequisites

Make sure the following are installed:

- Python
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/virgorithm/KAON_DLL_CANTEEN.git
cd KAON_DLL_CANTEEN
```

### 2. Set Up the Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Run Database Migrations

```bash
python manage.py migrate
python manage.py runserver
```

Backend URL: http://127.0.0.1:8000/

### 4. Set Up the Frontend

Open another terminal in the project directory:

```bash
cd frontend
npm install
npm run dev
```

### 5. Access the Application

Open your browser and visit:

http://localhost:5173/

Keep both servers running while using the application.

## 📂 Project Structure

```text
KAON_DLL_CANTEEN/
│
├── frontend/
│   └── Frontend application files
│
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   └── Backend application files
│
└── README.md
```

## 🎓 Project Information

**Institution:** Dalubhasaan ng Lungsod ng Lucena

**Project Name:** KAON – DLL Canteen

**Project Type:** Academic Web Development Project

---

<p align="center">
  <strong>KAON — Making campus food ordering easier, one order at a time.</strong>
  <br>
  © 2026 KAON – DLL Canteen
</p>
