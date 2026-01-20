from transformers import pipeline

# Load model only once (important for performance)
caption_generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)

def generate_caption(topic, platform):
    """
    Generates a social media caption based on topic and platform
    """

    prompt = (
        f"Write a creative, engaging social media caption for {platform}. "
        f"Topic: {topic}."
        f"Encourage engagement. And emojis. Keep it natural and human."
    )

    result = caption_generator(
        prompt,
        max_length=50,
        do_sample=True,
        temperature=0.7
    )

    return result[0]["generated_text"]


def build_prompt(topic: str, platform: str) -> str:
    """
    Creates platform-specific instruction prompt
    """

    if platform == "instagram":
        return f"Write a catchy Instagram caption with emojis about {topic}"

    elif platform == "linkedin":
        return f"Write a professional LinkedIn post about {topic}"

    elif platform == "twitter":
        return f"Write a short Twitter caption about {topic}"

    else:
        return f"Write a social media caption about {topic}"
