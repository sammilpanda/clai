import os
import subprocess
from google.genai import types
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in the specified working directory with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional arguments to pass to the Python script.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:
        # Resolve the full path
        full_path = os.path.abspath(os.path.join(working_directory, file_path))
        working_directory = os.path.abspath(working_directory)

        # Check if the full path is within the working directory
        if not full_path.startswith(working_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if the file exists and is a Python file
        if not os.path.isfile(full_path):
            return f'Error: File "{file_path}" not found.'

        if not full_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'

        # Run the Python file with subprocess
        try:
            completed_process = subprocess.run(
                ['python', full_path] + args,
                capture_output=True,
                text=True,
                cwd=working_directory,
                timeout=30
            )
        except subprocess.TimeoutExpired:
            return "Error: Process timed out after 30 seconds"
        except (OSError, subprocess.SubprocessError) as e:
            return f"Error: executing Python file: {e}"

        # Format the output
        output_parts = []
        
        if completed_process.stdout:
            output_parts.append(f"STDOUT:\n{completed_process.stdout.strip()}")
        
        if completed_process.stderr:
            output_parts.append(f"STDERR:\n{completed_process.stderr.strip()}")
        
        if completed_process.returncode != 0:
            output_parts.append(f"Process exited with code {completed_process.returncode}")
        
        if not output_parts:
            return "No output produced."
        
        return "\n\n".join(output_parts)

    except Exception as e:
        return f"Error: {str(e)}"