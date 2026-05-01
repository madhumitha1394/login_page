# 🔐 Django Login & Registration System

A simple Django-based web application that allows users to **register, login, and authenticate** securely.

---

## 📌 Features

* ✅ User Registration
* ✅ User Login Authentication
* ✅ Error Handling for Invalid Login
* ✅ Password Validation (Confirm Password)
* ✅ Django Messages Framework for Alerts
* ✅ Clean Frontend with HTML & CSS

---

## 🛠️ Technologies Used

* Python
* Django
* HTML5
* CSS3
* SQLite (default database)

---

## 📂 Project Structure

```
myproject/
│── myapp/
│   │── views.py
│   │── models.py
│   │── urls.py
│   │── templates/
│   │   │── login.html
│   │   │── register.html
│   │── static/
│       │── css/
│       │── js/
│
│── myproject/
│   │── settings.py
│   │── urls.py
│
│── manage.py
```

---

## ⚙️ Installation & Setup

1️⃣ Clone the repository

```bash
git clone <your-repo-link>
cd myproject
```

2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

3️⃣ Install dependencies

```bash
pip install django
```

4️⃣ Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

5️⃣ Run the server

```bash
python manage.py runserver
```

---

## 🚀 Usage

* Open browser and go to:
  `http://127.0.0.1:8000/`

### 🔹 Register

* Navigate to `/register/`
* Enter username, email, password
* Submit to create account

### 🔹 Login

* Navigate to `/login/`
* Enter registered username & password
* If incorrect → shows error message
* If correct → redirects to home page

---

## 🔑 URL Routes

| URL             | Description    |
| --------------- | -------------- |
| `/`             | Home Page      |
| `/login/`       | Login Page     |
| `/register/`    | Register Page  |
| `/do-login/`    | Login Logic    |
| `/do-register/` | Register Logic |

---

## ⚠️ Validation Rules

* Username must be unique
* Password and Confirm Password must match
* Invalid login shows error message

---

## 📸 Screenshots (Optional)

*Add your project screenshots here*

---

## 📌 Future Improvements

* 🔒 Password encryption enhancements
* 📧 Email verification
* 🔁 Forgot password functionality
* 👤 User profile dashboard

---

## 👩‍💻 Author

**Madhumitha**

* Aspiring Software Engineer
* Passionate about Web Development & Technology

---

## 📄 License

This project is for educational purposes.
