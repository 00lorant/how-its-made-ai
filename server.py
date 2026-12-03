from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import uuid
import time
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/", methods=["GET"])
def home():
    return send_from_directory(BASE_DIR, "index.html")


def create_scene_plan(topic):
    stages = [
        {
            "title": "Raw Materials",
            "visual": f"Realistic close-up footage showing the raw materials used to make {topic}.",
            "action": "Show where the materials come from and how they are collected.",
            "camera": "Cinematic close-up and wide establishing shots."
        },
        {
            "title": "Preparation",
            "visual": f"Industrial workers and machinery preparing materials for {topic}.",
            "action": "Show the materials being cleaned, sorted, and prepared.",
            "camera": "Detailed machinery shots and tracking footage."
        },
        {
            "title": "Processing",
            "visual": f"Modern factory machinery processing materials used to create {topic}.",
            "action": "Show the main transformation and manufacturing stages.",
            "camera": "Dynamic factory footage with multiple angles."
        },
        {
            "title": "Manufacturing",
            "visual": f"A realistic production line manufacturing {topic}.",
            "action": "Show the product taking shape on an industrial production line.",
            "camera": "Wide shots and close-ups of moving machinery."
        },
        {
            "title": "Quality Control",
            "visual": f"Factory workers and automated machines inspecting {topic}.",
            "action": "Show inspections and quality checks.",
            "camera": "Close-up inspection shots."
        },
        {
            "title": "Packaging",
            "visual": f"Automated packaging machines preparing finished {topic} products.",
            "action": "Show products being packaged, labeled, and prepared for shipment.",
            "camera": "Tracking shots following products along conveyor belts."
        }
    ]

    scenes = []

    for index, stage in enumerate(stages):
        scenes.append({
            "scene_number": index + 1,
            "duration_seconds": 10,
            "title": stage["title"],
            "visual_description": stage["visual"],
            "action": stage["action"],
            "camera_direction": stage["camera"],
            "narration": (
                f"Now let's look at {stage['title'].lower()} "
                f"as part of the process of making {topic}."
            )
        })

    return scenes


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

    scenes = create_scene_plan(topic)

    video_plan = {
        "id": job_id,
        "topic": topic,
        "duration": 60,
        "format": "9:16",
        "visual_style": "realistic",
        "status": "plan_created",
        "total_scenes": len(scenes),
        "scenes": scenes,
        "created_at": int(time.time())
    }

    return jsonify({
        "success": True,
        "message": "Video scene plan created successfully.",
        "video": video_plan
    })


@app.route("/api/status/<job_id>", methods=["GET"])
def status(job_id):
    return jsonify({
        "success": True,
        "job_id": job_id,
        "status": "plan_created",
        "message": "Scene plan is ready."
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "status": "healthy"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))

    app.run(
        host="0.0.0.0",
        port=port
    )
