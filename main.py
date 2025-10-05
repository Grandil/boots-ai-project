import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    verbose = False

    if len(sys.argv) < 3:
        print("Usage: python3 main.py <prompt> --verbose")
        sys.exit(1)
    
    if sys.argv[2] == "--verbose":
        verbose = True

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    model = "gemini-2.0-flash-001"
    user_prompt = sys.argv[1]
    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

    response = client.models.generate_content(model=model, contents=messages)
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.total_token_count - prompt_tokens
    print(response.text)
    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")


if __name__ == "__main__":
    main()


