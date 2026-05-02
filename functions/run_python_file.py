import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
            name="run_python_file",
            description="Runs a python file at a specified file location.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="This is the sub string for the subprocess at the file location",
                    ),
                    "args": types.Schema(
                        type=types.Type.ARRAY,
                        items=types.Schema(type=types.Type.STRING),
                        description="The optional arguments required for the subprocesses."
                    )
                },
                required=["file_path"]
            ),
        )

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        
        if not valid_target_dir: 
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_dir) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]

        if args != None:
            command.extend(args)

        run = subprocess.run(command, capture_output=True, cwd=abs_path, timeout=30, text=True)
        sub_string = ""
        
        if run.returncode != 0:
            sub_string += f"Process exited with code {run.returncode}"
        if run.stdout == "" and run.stderr == "":
            sub_string += "No output produced"
        if run.stdout != "":
            sub_string += f'\nSTDOUT: {run.stdout}'
        if run.stderr != "":    
            sub_string += f'\nSTDERR: {run.stderr}'

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    return sub_string