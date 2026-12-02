
from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid
import time

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "app": "How It's Made AI",
        "status": "online",
        "message": "AI video generator backend is running"
    })


@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}

    topic = data.get("topic", "").strip()

    if not topic:
        return jsonify({
            "success": False,
            "error": "Please enter a topic."
        }), 400

    if len(topic) > 200:
        return jsonify({
            "success": False,
            "error": "Topic must be 200 characters or less."
        }), 400

    job_id = str(uuid.uuid4())

    video_plan = {
        "id": job_id,
        "topic": topic,
        "duration": 60,
        "format": "9:16",
        "visual_style": "realistic",
        "status": "plan_created",
        "scenes": [],
        "created_at": int(time.time())
    }

    return jsonify({
        "success": True,
        "message": "Video plan created successfully.",
        "video": video_plan
    })


@app.route("/api/status/<job_id>", methods=["GET"])
def status(job_id):
    return jsonify({
        "success": True,
        "job_id": job_id,
        "status": "plan_created",
        "message": "Video plan is ready."
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "status": "healthy"
    })


if __name__ == "__main__":
    import os

    port = int(os.environ.get("PORT", 10000))

    app.run(
        host="0.0.0.0",
        port=port
    )
