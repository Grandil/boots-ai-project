import os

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
