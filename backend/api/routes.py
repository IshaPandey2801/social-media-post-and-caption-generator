from services.image_service import generate_image_from_colab
#from services.image_service import generate_image, image_to_base64
from flask import Blueprint, request, jsonify
from services.caption_service import generate_caption

api = Blueprint("api", __name__)

@api.route("/generate-caption", methods=["POST"])
def generate_caption_api():
    data = request.json

    topic = data.get("topic")
    platform = data.get("platform")

    if not topic or not platform:
        return jsonify({"error": "Topic and platform are required"}), 400

    caption = generate_caption(topic, platform)

    return jsonify({
        "caption": caption
    })


@api.route("/generate-image", methods=["POST"])
def generate_image_api():
    data = request.json

    topic = data.get("topic")
    platform = data.get("platform")

    if not topic or not platform:
        return jsonify({"error": "Topic and platform are required"}), 400

    try:
        image_base64 = generate_image_from_colab(topic, platform)
        return jsonify({"image": image_base64})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@api.route("/generate-post", methods=["POST"])
def generate_post_api():
    data = request.json
    topic = data.get("topic")
    platform = data.get("platform")

    if not topic or not platform:
        return jsonify({"error": "Topic and platform required"}), 400

    caption = ""
    image_base64 = ""

    try:
        caption = generate_caption(topic, platform)
    except Exception as e:
        caption = "⚠️ Caption generation failed, image generated successfully."

    try:
        image_base64 = generate_image_from_colab(topic, platform)
    except Exception as e:
        return jsonify({"error": "Image generation failed"}), 500

    return jsonify({
        "caption": caption,
        "image": image_base64
    })

@api.route("/image-health", methods=["GET"])
def image_health():
    try:
        # lightweight ping to colab client
        _ = generate_image_from_colab("test", "instagram")
        return jsonify({"status": "image_ok"})
    except:
        return jsonify({"status": "image_down"}), 500

