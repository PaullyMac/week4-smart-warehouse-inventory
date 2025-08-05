from flask import Flask

def create_app():
    app = Flask(__name__)

    @app.route("/health")
    def health():
        return {"status": "ok"}

    return app

# needed for `flask --app app.main run`
app = create_app()