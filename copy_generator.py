import os
import json
import time
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize Groq client
# Groq is used here because it offers high-speed inference for Llama models
client = Groq(api_key=GROQ_API_KEY)

# Using Llama-3.1-8b-instant: It's fast, free, and excellent at following JSON schemas
MODEL = "llama-3.1-8b-instant"

def generate_copy(brief):
    system_prompt = (
        "You are a professional advertising copywriter. "
        "Your goal is to provide creative copy based on a product brief. "
        "Strictly respond with valid JSON only."
    )

    user_prompt = f"""
Create 3 advertising variations for the following product brief:
{brief}

Each variation must include:
- headline
- tagline
- body
- cta

Output must be a single JSON object with keys: variation_1, variation_2, variation_3.
"""

    # Retry logic to handle API rate limits or connection errors
    max_retries = 3
    for attempt in range(max_retries):
        try:
            # Temperature Tuning: 0.7
            # Reason: We use 0.7 to allow for creative marketing language (variability)
            # while maintaining enough logical consistency to ensure valid JSON structure.
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=1000,
                response_format={"type": "json_object"} # Ensures output is parseable JSON
            )

            # Extract content and parse JSON
            output_content = response.choices[0].message.content
            return json.loads(output_content)

        except Exception as e:
            print(f"Error on attempt {attempt + 1}: {e}")
            if attempt < max_retries - 1:
                time.sleep(2)  # Graceful wait before retry
            else:
                return {"error": "Failed after 3 attempts"}


