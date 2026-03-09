import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

  try:
    base_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(base_path, file_path))
    valid_target_dir = os.path.commonpath([base_path, target_dir]) == base_path

    if not valid_target_dir:
      return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')

    if not os.path.isfile(target_dir):
      return f'Error: "{file_path}" does not exist or is not a regular file'

    if not target_dir.endswith(".py"):
      return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_dir]

    if args:
      command.extend(args)

    result = subprocess.run(command, capture_output=True, text=True, timeout=30)

    if result.returncode != 0:
      return f"Process exited with code {result.returncode}"

    if not result.stdout and not result.stderr:
      return "No output produced"

    return f"STDOUT: {result.stdout.strip()}\nSTDERR:{result.stderr.strip()}"

  except Exception as e:
    return f"Error: {str(e)}"



schema_run_python_file = types.FunctionDeclaration(
  name="run_python_file",
  description="Executes a Python file located in the working directory and returns its output. Optionally, you can provide command-line arguments to the script.",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "working_directory": types.Schema(
            type=types.Type.STRING,
            description="The directory where the Python file is located and where execution should occur."
        ),
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The relative path to the Python file that should be executed."
        ),
        "args": types.Schema(
            type=types.Type.ARRAY,
            description="Optional command-line arguments to pass to the Python script.",
            items=types.Schema(
                type=types.Type.STRING,
                description="A single command-line argument."
            )
        )
    },
    required=["working_directory", "file_path"]
  )
)