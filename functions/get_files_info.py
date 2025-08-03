import os
from google import genai
from google.genai import types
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

def get_files_info(working_directory, directory="."):
    try:
        # Resolve the full path
        full_path = os.path.abspath(os.path.join(working_directory, directory))
        working_directory = os.path.abspath(working_directory)

        # Check if the full path is within the working directory
        if not full_path.startswith(working_directory):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if the path is a directory
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        # List directory contents and build the result string
        output_lines = []
        for entry in os.listdir(full_path):
            entry_path = os.path.join(full_path, entry)
            is_dir = os.path.isdir(entry_path)
            try:
                file_size = os.path.getsize(entry_path)
            except OSError as e:
                return f"Error: Failed to get size of '{entry}': {str(e)}"
            output_lines.append(
                f"- {entry}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: {str(e)}"
