from groq import Groq
import os

# Get API key from environment variable
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    raise EnvironmentError("GROQ_API_KEY environment variable is not set.")

# Initialize Groq client
client = Groq(api_key=api_key)

# User Inputs
text = input("Share text pls that you want to translate: ").strip()
input_language = input("Enter the language you want to translate from: ").strip()
output_language = input("Enter the language you want to translate to: ").strip()

# Check empty input
if not text:
    print("No input provided. Exiting.")
    exit(0)

try:
    # We are using llama-3.3-70b-versatile model
    # because it performs very well for multilingual translation tasks.
    r = client.chat.completions.create(
        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "system",
                "content": (
                    f"Translate the following text from {input_language} to {output_language}. "
                    "Output only the translated text with no explanation or extra commentary."
                ),
            },
            {
                "role": "user",
                "content": text,
            },
        ],

        max_tokens=1024,
        temperature=0.7,
        top_p=0.9,
        frequency_penalty=0.5,
        presence_penalty=0.8,
        stream=False,
    )

    # Extract translated response
    full_response = r.choices[0].message.content.strip()

    print("\nTranslated Text:\n")
    print(full_response)

except Exception as e:
    print(f"Error communicating with API: {e}")