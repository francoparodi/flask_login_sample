"""WSGI entry point, e.g. ``gunicorn -w 2 -b 0.0.0.0:8080 wsgi:app``."""

from login_sample import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
