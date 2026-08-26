# Madan_K_G AI/ML Portfolio — Python + Flask

A premium responsive portfolio built with Python, Flask, HTML and CSS.
No JavaScript is required.

## Run locally

Windows:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Customize

Edit `app.py` to change:
- email
- GitHub
- LinkedIn
- LeetCode

Put your files in:
- `static/assets/profile.jpg`
- `static/assets/resume.pdf`

Edit `templates/index.html` for projects, education and achievements.

## Production

Use a WSGI server such as Gunicorn:
```bash
gunicorn app:app
```

The contact form is demo-only until connected to an email service.
