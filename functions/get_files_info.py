import os

try:
    def get_files_info(working_directory: str, directory: str = ".") -> str:
        working_abs_path = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(working_abs_path, directory))
        validate_path = os.path.commonpath([working_abs_path, target_abs_path]) == working_abs_path
        if not validate_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_abs_path):
            return f'Error: "{directory}" is not a directory'
        if validate_path:
            target_contents = os.listdir(target_abs_path)
            data = []
            for file in target_contents:
                file_path = os.path.join(target_abs_path, file)
                name = file
                size = os.path.getsize(file_path)
                is_directory = os.path.isdir(file_path)
                data.append(f"  - {name}: file_size={size} bytes, is_dir={is_directory}")
            return "\n".join(data)
except RuntimeError:
    print("Error: function could not be executed")

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
