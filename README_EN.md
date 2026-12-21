## ⚖️ Legal Management System – Flask + MySQL

A complete web system for law firm management, developed with Python (Flask) and MySQL, featuring authentication, process control, clients, deadlines, document uploads and Google Calendar integration.

This project was built focusing on real backend architecture, security and professional development practices.

## 🚀 Features

✔️ User authentication (Admin, Lawyer, Client)
✔️ Client management
✔️ Legal case (process) management
✔️ Deadlines and hearings
✔️ File upload (PDF documents)
✔️ Google Calendar integration
✔️ Role-based access control
✔️ Lawyer and client dashboards
✔️ Secure sessions and password hashing

## 🛠️ Technologies

Python 3

Flask

MySQL

SQLAlchemy

HTML, CSS, JavaScript

Google Calendar API

dotenv (.env)

Werkzeug (password hashing)

## 📂 Project Structure
Sistema-Juridico-Flask/
│
├── app.py
├── google_calendar.py
├── requirements.txt
├── .env (ignored)
├── templates/
│   ├── login.html
│   ├── painel_advogado.html
│   ├── painel_cliente.html
│   ├── processos.html
│   └── ...
├── static/
│   ├── css/
│   └── js/
└── uploads/

## Local demonstration only

This legacy portfolio project is not a production system. Use fictional data only.
Refer to the [Portuguese README](README.md) for the complete setup, architecture and security limitations.

Copy `.env.example` to `.env` and enter a randomly generated `SECRET_KEY`.
Keep external integrations off, use disposable SQLite and run:

```bash
python -m pip install -r requirements.txt
flask --app app init-demo
flask --app app run --host 127.0.0.1
python -m unittest discover -s tests -v
```

Demo accounts use randomly generated passwords. The demo command never deletes existing data.
CI checks changes without deploying. Existing credentials in Git history must not be reused.

## 🎯 Project Goal

This project was built as a professional portfolio, demonstrating:

Real backend development

API integration

Authentication & security

MVC architecture

Relational database

Development and demonstration structure

## 👨‍💻 Author

Anderson Junior
GitHub: https://github.com/Anderson0100