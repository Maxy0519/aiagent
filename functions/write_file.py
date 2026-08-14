import os

try:
    def write_file(working_directory: str, file_path: str, content: str) -> str:
        working_abs_path = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(working_abs_path, file_path))
        validate_path = os.path.commonpath([working_abs_path, target_abs_path]) == working_abs_path
        if not validate_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_abs_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_abs_path), exist_ok=True)
        with open(target_abs_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
except RuntimeError:
    print("Error: function could not be executed")

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specified file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file relative to the working directory"
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file"
                }
            },
            "required": ["file_path", "content"]
        },
    },
}
