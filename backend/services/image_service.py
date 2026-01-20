from gradio_client import Client
import base64
from io import BytesIO
from PIL import Image

# 🔗 YOUR CURRENT COLAB LINK (no trailing slash)
COLAB_IMAGE_API_URL = "https://f05b7ba6b632f43b50.gradio.live"

# Create client ONCE
client = Client(COLAB_IMAGE_API_URL)


def generate_image_from_colab(topic: str, platform: str) -> str:
    """
    Calls Colab Stable Diffusion via gradio_client
    Returns Base64 image string
    """

    # Call the Gradio function
    result = client.predict(
        topic,
        platform,
        api_name="/predict"   # default Gradio API
    )

    # result is a PIL image or file path
    if isinstance(result, Image.Image):
        buffer = BytesIO()
        result.save(buffer, format="PNG")
        return base64.b64encode(buffer.getvalue()).decode("utf-8")

    # If result is a file path
    if isinstance(result, str):
        with open(result, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")

    raise Exception("Unexpected response from Colab")
