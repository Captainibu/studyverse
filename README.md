# 📚 StudyVerse

**StudyVerse** is a web-based study management application developed as my **CS50 Final Project**. It helps students organize their academic life by managing subjects, tasks, and notes through a clean and user-friendly dashboard.

# YOUR PROJECT TITLE
#### Video Demo: (https://drive.google.com/file/d/1Dcvu6ADlj3lt_GYxjTll_w8Zcx_d40fK/view?usp=drive_link)
#### Description:


### 🔐 User Authentication
- User Registration
- Secure Login
- Logout
- Password Hashing using Werkzeug
- Session Management

### 📊 Dashboard
- Personalized welcome message
- Total Subjects
- Completed Tasks
- Total Notes
- Study overview

### ✅ Task Manager
- Add Tasks
- View Tasks
- Mark Tasks as Completed
- Delete Tasks
- Priority Levels
- Due Dates

### 📚 Subject Manager
- Add Subjects
- View Subjects
- Track Progress
- Track Study Hours
- Delete Subjects

### 📝 Notes Manager
- Add Notes
- View Notes
- Categorize Notes
- Delete Notes

---

## 🛠 Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Jinja2
- Werkzeug

---

## 📂 Project Structure

```
studyverse/
│
├── app.py
├── helpers.py
├── schema.sql
├── studyverse.db
├── requirements.txt
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── layout.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    ├── tasks.html
    ├── subjects.html
    └── notes.html
```

---

## 💾 Database

StudyVerse uses **SQLite** with three main tables.

### Users

- id
- name
- email
- hash

### Tasks

- id
- user_id
- title
- priority
- due_date
- status

### Subjects

- id
- user_id
- name
- progress
- study_hours

### Notes

- id
- user_id
- title
- category
- content

---

## ▶️ Installation

Clone the repository.

```bash
git clone <your-github-repository>
```

Open the project.

```bash
cd studyverse
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Run the application.

```bash
python app.py
```

Open your browser.

```
http://127.0.0.1:8080
```

---

## 🎯 Future Improvements

- Edit Tasks
- Edit Notes
- Edit Subjects
- Search Functionality
- Dark Mode
- Pomodoro Timer
- Analytics Dashboard
- Calendar Integration
- Responsive Mobile UI

---

## 📸 Screenshots

Add screenshots of:

- Home Page
- Dashboard
- Task Manager
- Subject Manager
- Notes Manager

---

## 👨‍💻 Author

**Ibolin Viahul**

CS50 Final Project — 2026

---

## 📜 License

This project was created for educational purposes as part of Harvard University's CS50 course.