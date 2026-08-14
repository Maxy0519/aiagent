import os
import subprocess

try:
    def run_python_file(
        working_directory: str, file_path: str, args: list[str] | None = None
    ) -> str:
        working_abs_path = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(working_abs_path, file_path))
        validate_path = os.path.commonpath([working_abs_path, target_abs_path]) == working_abs_path
        if not validate_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_abs_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_abs_path] + (args or [])
        ran = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output = ""
        if ran.returncode != 0:
            output += f"Process exited with code {ran.returncode}"
        if ran.stdout == None and ran.stderr == None:
            output += "No output produced"
        return output + f"STDOUT: {ran.stdout}\nSTDERR: {ran.stderr}"
except RuntimeError:
    print("Error: function could not be executed")

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file in the specified working directory with optional arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file relative to the working directory"
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "Optional arguments for the Python file"
                }
            },
            "required": ["file_path"]
        },
    },
}
