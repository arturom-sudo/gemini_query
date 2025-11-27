# Import necessary libraries
import os
from google import genai
from google.genai.errors import APIError

# Set API key from environment variable
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()


# Function to query Gemini model
def gemini_query(prompt):
    """
    Checks for the GEMINI_API_KEY in environment variables and queries the Gemini model using the genai library.
    ️Args:
        prompt (str): The input prompt to send to the Gemini model.
    ️Returns:
        None
    ️Raises:
        APIError: If there is an error with the API request.
    ️Example:
        query_gemini_with_dotenv("¿Qué es un algoritmo?")
    ️Notes:
        Ensure that the .env file contains the line: GEMINI_API_KEY=your_api_key_here
    ️⚠️ Make sure to handle exceptions for API errors and other unexpected issues.
    """
    # ⚠️ Verify that the API key is set
    if not os.getenv("GEMINI_API_KEY"):
        print("\n[ERROR] The GEMINI_API_KEY environment variable is not set.")
        print(
            "Make sure to create a .env file with the line: GEMINI_API_KEY=your_api_key_here"
        )
        return

    try:
        # The genai.Client() automatically picks up the API key from the environment variable
        client = genai.Client()

        model = "gemini-2.5-flash"

        print(f"Sending prompt to {model}: '{prompt[:40]}...'")

        response = client.models.generate_content(
            model=model,
            contents=prompt,
        )

        print("\n--- Request from Gemini ---")
        print(response.text)
        print("---------------------------")

    except APIError as e:
        print(f"\n[API ERROR]: {e}")
        print("Verify your API key and ensure you have access to the Gemini model.")
    except Exception as e:
        print(f"\n[ERROR]: {e}")


# --- Use example ---
question = input("Enter your question for Gemini: ")
gemini_query(question)
