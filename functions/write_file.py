import os
from google.genai import types

def write_file(working_directory, file_path, content):
    
    abs_work_path = os.path.abspath(working_directory)
    abs_new_path = os.path.abspath(os.path.join(working_directory, file_path))
    #check if new path is within the working directory
    list_a = abs_work_path.split(os.sep)
    list_b = abs_new_path.split(os.sep)
    if list_a != list_b[:len(list_a)]:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        if os.path.exists(abs_new_path) == False:
            os.makedirs(os.path.dirname(abs_new_path), exist_ok=True)
        with open(abs_new_path, 'w') as file:
            file.write(content)
    except Exception as e:
        return f"Error: {e}"
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes data to a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filepath to the file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
    ),
)