import os
from config import MAX_CHARS

try:
    def get_file_content(working_directory: str, file_path: str) -> str:
        working_abs_path = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(working_abs_path, file_path))
        validate_path = os.path.commonpath([working_abs_path, target_abs_path]) == working_abs_path
        if not validate_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        if validate_path:
            with open(target_abs_path) as t:
                content = t.read(MAX_CHARS)
                if t.read(MAX_CHARS + 1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
except RuntimeError:
    print("Error: function could not be executed")

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Retrieves the content of a specified file relative to the working directory, with a maximum character limit",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file relative to the working directory"
                }
            },
            "required": ["file_path"]
        },
    },
}
