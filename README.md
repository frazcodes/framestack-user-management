# User Management System - FarmStack

A full-stack User Management application built with **FarmStack** (FastAPI, React, MongoDB).

## Features

- User Registration & Login (JWT Authentication)
- CRUD Operations for Users
- Responsive UI with Tailwind CSS
- Secure Password Hashing
- Modern React with Vite

## Tech Stack

### Backend
- FastAPI - Modern Python web framework
- MongoDB - NoSQL database
- Beanie - Async ODM for MongoDB
- PyJWT - JSON Web Tokens for authentication
- Passlib - Password hashing

### Frontend
- React 18 - UI library
- Vite - Build tool
- React Router - Navigation
- Axios - HTTP client
- Tailwind CSS - Styling
- Lucide React - Icons

## Project Structure

```
FarmStack_User_Management-main/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   └── user_routes.py
│   │   └── schemas/
│   │       ├── __init__.py
│   │       └── user_schema.py
│   ├── main.py
│   ├── requirements.txt
│   ├── .env
│   └── .env.example
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── Layout.jsx
    │   │   └── ProtectedRoute.jsx
    │   ├── context/
    │   │   └── AuthContext.jsx
    │   ├── pages/
    │   │   ├── Login.jsx
    │   │   ├── Register.jsx
    │   │   ├── Dashboard.jsx
    │   │   ├── UserList.jsx
    │   │   └── UserForm.jsx
    │   ├── App.jsx
    │   ├── index.css
    │   └── main.jsx
    ├── index.html
    ├── package.json
    ├── vite.config.js
    ├── tailwind.config.js
    └── postcss.config.js
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- MongoDB (local or MongoDB Atlas)

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
# Edit .env file with your MongoDB URL
cp .env.example .env

# Run the server
python main.py
```

Backend will run on `http://localhost:8000`

API Documentation available at `http://localhost:8000/docs`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will run on `http://localhost:3000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /users/register | Register new user |
| POST | /users/login | User login |
| GET | /users/ | Get all users |
| GET | /users/me | Get current user |
| GET | /users/{id} | Get user by ID |
| PUT | /users/{id} | Update user |
| DELETE | /users/{id} | Delete user |
| GET | / | Root endpoint |
| GET | /health | Health check |

## Environment Variables

### Backend (.env)
```
MONGO_URL=mongodb+srv://username:password@cluster.mongodb.net/
SECRET_KEY=your-secret-key
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

## Usage

1. Register a new account or login with existing credentials
2. View the Dashboard for user statistics
3. Navigate to Users page to view all users
4. Add new users using the "Add User" button
5. Edit or delete users from the users list

## Author

Created with FarmStack - FastAPI + React + MongoDB
