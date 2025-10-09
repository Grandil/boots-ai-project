import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    if file_path.endswith('.py') == False:
        return f'Error: "{file_path}" is not a Python file.'
    
    abs_work_path = os.path.abspath(working_directory)
    abs_new_path = os.path.abspath(os.path.join(working_directory, file_path))
    #check if new path is within the working directory
    list_a = abs_work_path.split(os.sep)
    list_b = abs_new_path.split(os.sep)
    if list_a != list_b[:len(list_a)]:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
   
    try:
        if os.path.exists(abs_new_path) == False:
            return f'Error: File "{file_path}" not found.'
    except Exception as e:
        return f"Error: {e}"
    
    try:
        result = subprocess.run(['python3', abs_new_path] + args, capture_output=True, text=True, timeout=30)
        
        if result.returncode != 0:
            return f'Process exited with code {result.returncode}'
        if result == None:
            return 'No output produced.'
        return f"STDOUT:{result.stdout} \n STDERR:{result.stderr}"
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filepath to the file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="A list of string arguments to pass to the python file when executing it.",
            ),
        },
    ),
)