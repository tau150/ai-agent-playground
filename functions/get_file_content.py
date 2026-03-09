
import os
from google.genai import types
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
  try:
    base_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(base_path, file_path))
    valid_target_dir = os.path.commonpath([base_path, target_dir]) == base_path

    if not valid_target_dir:
      return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

    if not os.path.isfile(target_dir):
      return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_dir, "r") as f:
        content = f.read(MAX_CHARS)

        if f.read(1):
          content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return content
  except Exception as e:
    return f"Error: {str(e)}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file located in the working directory. If the file exceeds the maximum allowed characters, the content will be truncated.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The base directory where the file is located."
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the file to read from the working directory."
            )
        },
        required=["working_directory", "file_path"]
    )
)