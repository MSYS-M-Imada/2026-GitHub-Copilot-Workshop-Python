from flask import Flask, jsonify, request, render_template

from models import PomodoroStore


def create_app(config=None):
    app = Flask(__name__)

    if config:
        app.config.update(config)

    store = PomodoroStore()

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/api/stats", methods=["GET"])
    def get_stats():
        return jsonify(store.get_today_stats())

    @app.route("/api/stats", methods=["POST"])
    def post_stats():
        data = request.get_json()
        duration = data.get("duration_minutes", 25) if data else 25
        store.add_session(duration)
        return jsonify(store.get_today_stats()), 201

    app.store = store
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=app.config.get("DEBUG", False))
