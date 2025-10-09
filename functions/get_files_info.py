import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    abs_work_dir = os.path.abspath(working_directory)
    abs_new_dir = os.path.abspath(os.path.join(working_directory, directory))
    items = []

    #check if new path is within the working directory
    list_a = abs_work_dir.split(os.sep)
    list_b = abs_new_dir.split(os.sep)
    if list_a != list_b[:len(list_a)]:
        return f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory"
    if os.path.isdir(abs_new_dir) != True:
        return f'Error: "{directory}" is not a directory'

    for item in os.listdir(abs_new_dir):
        try:
            is_dir = os.path.isdir(os.path.join(abs_new_dir, item))
            size = os.path.getsize(os.path.join(abs_new_dir, item))
            items.append(f"- {item}: file-size={size} bytes, is_dir={is_dir}")
        except Exception as e:
            return f"Error: {e}"
    return "\n".join(items)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
