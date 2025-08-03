import os
from config import MAX_CHARS
from google.genai import types
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory. If not provided, reads from the working directory itself.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        # Resolve the full path
        full_path = os.path.abspath(os.path.join(working_directory, file_path))
        working_directory = os.path.abspath(working_directory)

        # Check if the full path is within the working directory
        if not full_path.startswith(working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if the path is a file
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read the file content
        with open(full_path, 'r') as file:
            content = file.read(MAX_CHARS)
        if len(content) == MAX_CHARS:
            content += f"[...File {file_path} truncated at {MAX_CHARS} characters]"
        return content

    except Exception as e:
        return f"Error: {str(e)}"