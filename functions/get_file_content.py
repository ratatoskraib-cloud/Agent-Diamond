import os
from config import MAX_CHARACTERS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
            name="get_file_content",
            description="Reads the first 10 000 character in a file at the targeted path.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="The location to retrieve the file content from",
                    ),
                },
                required=["file_path"]
            ),
        )

def get_file_content(working_directory, file_path):
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path, target_file]) == abs_path
        
        if not valid_target_file: 
            return f'Error: Cannot read "{file_path}" as it is outside the working directory'
        if os.path.isfile(target_file) == False:
            return f'Error: File not found or is not a regular file: {file_path}'
    
        with open(target_file, 'r') as file:
            file_content_string = file.read(MAX_CHARACTERS)
            if file.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
        
    except Exception as e:
        return f"Error: {e}"
    
    return file_content_string
    