import os
import threading
from get_images import get_images_Rover
from flask import Flask, render_template
from config import STATIC_DIR, ensure_static_dirs

app = Flask(__name__)

ensure_static_dirs()


def get_rover_photos(rover_name):
    save_dir = STATIC_DIR / rover_name
    if not save_dir.exists():
        return []

    images = [f for f in os.listdir(save_dir) if f.endswith((".jpg", ".jpeg", ".png"))]

    def safe_mtime(filename):
        try:
            return os.path.getmtime(save_dir / filename)
        except OSError:
            return 0

    images.sort(key=safe_mtime, reverse=True)
    return [f"{rover_name}/{img}" for img in images]


@app.route("/")
def index():
    return render_template("index.html", title="NASA Image Scraper")


@app.route("/curiosity")
def curiosity():
    photos = get_rover_photos("Curiosity")
    return render_template("curiosity.html", title="Curiosity", photos_curiosity=photos)


@app.route("/perseverance")
def perseverance():
    photos = get_rover_photos("Perseverance")
    return render_template(
        "perseverance.html", title="Perseverance", photos_perseverance=photos
    )


@app.route("/deep-space")
def deep_space():
    photos = get_rover_photos("DeepSpace")
    return render_template(
        "deep_space.html", title="Deep Space", photos_deep_space=photos
    )


@app.route("/solar-system")
def solar_system():
    photos = get_rover_photos("SolarSystem")
    return render_template(
        "solar_system.html", title="Solar System", photos_solar_system=photos
    )


if __name__ == "__main__":
    images_thread = threading.Thread(target=get_images_Rover, daemon=True)
    images_thread.start()
    app.run(debug=True, use_reloader=False, host="0.0.0.0", port=5001)
