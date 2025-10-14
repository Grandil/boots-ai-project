from .get_files_info import get_files_info, schema_get_files_info
from .get_file_content import get_file_content, schema_get_file_content
from .write_file import write_file, schema_write_file
from .run_python_file import run_python_file, schema_run_python_file
from google.genai import types

available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )

def call_function(function_call_part, verbose=False):
    working_directory = "./calculator"
    function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    if function_call_part.name not in function_map:
        return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"error": f"Unknown function: {function_call_part.name}"},
            )
        ],
        )
    else:
        function_to_call = function_map[function_call_part.name]
        args_with_working_dir = {**function_call_part.args, "working_directory": working_directory}
        function_result = function_to_call(**args_with_working_dir)

        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": function_result},
                )
            ],
        )