# 🗳️ Online Voting System

A secure Online Voting System built with **Python, Flask, SQLAlchemy, Flask-Login, WTForms, Bootstrap, and SQLite**. The system allows administrators to create and manage polls while registered users can securely cast one vote per poll and view results when they are published.

---

## 📌 Features

### 👨‍💼 Admin Features
- Admin Login
- Dashboard with statistics
- Create new polls
- Add voting options
- Edit existing polls
- Delete polls
- Set poll start and end time
- Show/Hide poll results
- View poll results

### 👤 User Features
- User Registration
- User Login
- Secure Authentication
- View active polls
- Vote only once per poll
- Voting available only during scheduled time
- View results (only when enabled by admin)

---

## 🛠️ Technologies Used

- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- WTForms
- SQLite
- Bootstrap 5
- HTML5
- Jinja2

---

## 📂 Project Structure

```
Online-Voting-System/
│
├── app.py
├── routes.py
├── models.py
├── forms.py
├── admin_forms.py
├── extensions.py
├── config.py
├── create_admin.py
├── voting.db
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── polls.html
│   ├── admin_dashboard.html
│   ├── create_poll.html
│   ├── add_option.html
│   └── results.html
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/Online-Voting-System.git

cd Online-Voting-System
```

---

### 2. Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install flask flask_sqlalchemy flask_login flask_wtf email_validator werkzeug
```

---

### 4. Run Application

```bash
python app.py
```

Flask will create the SQLite database automatically.

---

### 5. Create Admin Account

```bash
python create_admin.py
```

Default Admin Credentials

Email

```
admin@gmail.com
```

Password

```
admin123
```

---

## 🚀 How It Works

### Admin

- Login as Admin
- Create Poll
- Add Options
- Set Start Time
- Set End Time
- Publish Results
- Manage Polls

### User

- Register Account
- Login
- View Active Polls
- Vote Once
- View Results after Admin publishes them

---

## 🗃️ Database Models

### User

- id
- username
- email
- password
- role

### Poll

- id
- title
- description
- is_active
- show_results
- start_time
- end_time

### Option

- id
- option_text
- poll_id

### Vote

- id
- user_id
- poll_id
- option_id

---

## 🔐 Security Features

- Password Hashing
- Login Authentication
- Admin Authorization
- One Vote Per User
- Poll Time Validation
- Protected Routes

---

## 📸 Screens

- Home Page
- Login
- Registration
- Admin Dashboard
- Create Poll
- Add Option
- Polls
- Voting
- Results Dashboard

---

## 🔮 Future Improvements

- Email Verification
- Password Reset
- Poll Images
- User Profile
- Live Result Charts
- Search Polls
- Export Results to PDF/Excel
- Mobile Responsive Improvements
- Dark Mode
- Flask-Migrate Support

---

## 👨‍💻 Author

**Muhammad Usman**
