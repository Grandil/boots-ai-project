import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function


def main():
    verbose = False
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Write to, or overwrite files
    - Execute Python files with optional arguments

    When the user says "run" followed by a filename, use the run_python_file function to execute that file.

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    if len(sys.argv) > 3:
        print("Usage: python3 main.py <prompt> --verbose")
        sys.exit(1)
    
    if "--verbose" in sys.argv:
        verbose = True

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    model = "gemini-2.0-flash-001"
    user_prompt = sys.argv[1]
    messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

    response = client.models.generate_content(
        model=model,
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
        )
    
    if not response.function_calls:
        return response.text
    
    for function_call_part in response.function_calls:
        function_response = call_function(function_call_part, verbose=verbose)
        if function_response.parts[0].function_response.response is not None:
            if verbose:
                print(f"-> {function_response.parts[0].function_response.response}")
        else:
            raise Exception("Function response is empty")

    if verbose:
        print(f"User prompt: {user_prompt}")
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.total_token_count - prompt_tokens
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")


if __name__ == "__main__":
    main()


