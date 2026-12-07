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
    normalized = topic.lower()

    if "potato chip" in normalized or "potato chips" in normalized or normalized == "chips":
        stages = [
            ("Potato Selection", "Fresh potatoes arriving at a food factory.", "Workers inspect and sort the potatoes.", "Wide factory shot followed by close-ups."),
            ("Washing", "Potatoes moving through industrial washing machines.", "Machines wash away dirt and prepare the potatoes.", "Close-up tracking shots."),
            ("Slicing", "Clean potatoes passing through precision slicing machines.", "Machines cut potatoes into thin, even slices.", "Detailed slow-motion close-ups."),
            ("Frying", "Potato slices moving through large industrial fryers.", "The slices are cooked until crisp and golden.", "Tracking shots along the fryer."),
            ("Seasoning", "Freshly cooked chips moving through rotating seasoning drums.", "Seasoning is distributed across the chips.", "Close-ups of the rotating equipment."),
            ("Packaging", "Finished potato chips being weighed and sealed in bags.", "Machines package the chips for distribution.", "Follow the bags along the conveyor belt.")
        ]

    elif "chocolate" in normalized:
        stages = [
            ("Cocoa Harvesting", "Cocoa pods being harvested from cocoa trees.", "Workers collect ripe cocoa pods.", "Wide shots of the cocoa farm."),
            ("Bean Preparation", "Cocoa beans being removed from pods and prepared.", "Beans are fermented, dried, and sorted.", "Close-up shots of the beans."),
            ("Roasting", "Cocoa beans moving through an industrial roasting machine.", "Heat develops the beans' chocolate flavor.", "Close-ups of the roasting equipment."),
            ("Grinding", "Roasted cocoa beans being ground into cocoa mass.", "Machines grind the beans into a smooth paste.", "Detailed machinery shots."),
            ("Chocolate Making", "Chocolate being mixed and refined in large factory machines.", "Ingredients are blended and the chocolate is processed.", "Smooth tracking shots."),
            ("Molding and Packaging", "Chocolate flowing into molds before being wrapped.", "The chocolate is cooled, released from molds, and packaged.", "Close-ups of the production line.")
        ]

    elif "ice cream" in normalized:
        stages = [
            ("Ingredient Preparation", "Milk, cream, sugar, and other ingredients arriving at a factory.", "Ingredients are checked and measured.", "Wide shots and close-ups."),
            ("Mixing", "Ingredients flowing into large stainless-steel mixing tanks.", "Machines combine the ingredients into a mixture.", "Close-up shots of mixing."),
            ("Pasteurization", "Ice cream mixture moving through heating equipment.", "The mixture is heat-treated for food safety.", "Tracking shots through the equipment."),
            ("Cooling", "The mixture moving through industrial cooling systems.", "The mixture is cooled before further processing.", "Detailed machinery shots."),
            ("Freezing", "Ice cream becoming thick inside a continuous freezer.", "Air is incorporated as the mixture freezes.", "Close-ups of the freezing process."),
            ("Packaging", "Finished ice cream being filled into containers and sealed.", "Containers are labeled and prepared for shipment.", "Conveyor-belt tracking shots.")
        ]

    elif "bread" in normalized:
        stages = [
            ("Ingredient Preparation", "Flour, water, yeast, and other ingredients in a bakery factory.", "Ingredients are measured and prepared.", "Wide establishing shots."),
            ("Mixing", "Ingredients being combined inside industrial dough mixers.", "Machines mix everything into dough.", "Close-up machinery shots."),
            ("Kneading", "Large batches of dough moving through kneading equipment.", "The dough is worked until it develops the right texture.", "Tracking shots."),
            ("Rising", "Dough resting inside a temperature-controlled proofing room.", "The dough rises before baking.", "Slow tracking shots."),
            ("Baking", "Loaves moving through a large industrial oven.", "The dough bakes into finished bread.", "Close-ups of the oven and loaves."),
            ("Packaging", "Fresh bread being cooled, sliced, and wrapped.", "Machines package the bread for delivery.", "Conveyor-belt tracking shots.")
        ]

    else:
        stages = [
            ("Raw Materials", f"Raw materials used to make {topic} arriving at a modern factory.", "Show where the materials come from and how they are collected.", "Cinematic close-up and wide shots."),
            ("Preparation", f"Materials for {topic} being prepared inside a factory.", "Show materials being cleaned, sorted, and prepared.", "Detailed machinery shots."),
            ("Processing", f"Industrial machinery processing materials for {topic}.", "Show the main transformation process.", "Dynamic factory footage."),
            ("Manufacturing", f"A production line manufacturing {topic}.", "Show the product taking shape.", "Wide shots and close-ups."),
            ("Quality Control", f"Finished {topic} products being inspected.", "Show workers and machines checking product quality.", "Close-up inspection shots."),
            ("Packaging", f"Finished {topic} products being packaged.", "Show products being prepared for shipment.", "Tracking shots along conveyor belts.")
        ]

    scenes = []

    for index, stage in enumerate(stages):
        title, visual, action, camera = stage

        scenes.append({
            "scene_number": index + 1,
            "duration": 10,
            "duration_seconds": 10,
            "title": title,
            "visual_description": visual,
            "action": action,
            "camera_direction": camera,
            "narration": (
                f"Next, let's look at {title.lower()} "
                f"in the process of making {topic}."
            )
        })

    return scenes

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
