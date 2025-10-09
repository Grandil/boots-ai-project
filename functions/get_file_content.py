import os
from google.genai import types

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):

    abs_work_path = os.path.abspath(working_directory)
    abs_new_path = os.path.abspath(os.path.join(working_directory, file_path))
    #check if new path is within the working directory
    list_a = abs_work_path.split(os.sep)
    list_b = abs_new_path.split(os.sep)
    if list_a != list_b[:len(list_a)]:
        return f"Error: Cannot read \"{file_path}\" as it is outside the permitted working directory"
    if os.path.isfile(abs_new_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(abs_new_path, 'r') as file:
            content = file.read(MAX_CHARS)
            if len(content) == MAX_CHARS:
                content += f"[...File \"{file_path}\" truncated at 10000 characters]"
            return content
    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filepath to the file, relative to the working directory.",
            ),
        },
    ),
)