# 🎬 Movie Collection Flask App

A simple Flask web application for managing a personal movie collection.  
You can search movies from TMDB, add them to a local database, update ratings and reviews, and delete movies.

---

## 🚀 Features

- Search movies using TMDB API
- Add movies to SQLite database
- Edit rating, review, and ranking
- Delete movies
- Movies sorted by rating
- Flask + SQLAlchemy ORM
- Bootstrap UI

---

## 🛠 Tech Stack

- Python
- Flask
- Flask-Bootstrap
- Flask-SQLAlchemy
- SQLite
- TMDB API

---

## 📁 Project Structure

```
project/
│
├── app.py
├── requirements.txt
├── ultils.py
├── update_form.py
├── templates/
│ ├── index.html
│ ├── add.html
│ ├── edit.html
│ └── select.html
│
└── README.md
```


---

## ⚙️ Setup Instructions

### 1. Create virtual environment (recommended)

```bash
python -m venv venv
```

- Windows:
```bash
venv\Scripts\activate
```
- Mac/Linux:
```bash
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3.Run Application
```bash
python main.py
```