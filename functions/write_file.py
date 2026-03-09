import os
from google.genai import types

def write_file(working_directory, file_path, content):
  try:
      base_path = os.path.abspath(working_directory)
      target_dir = os.path.normpath(os.path.join(base_path, file_path))
      valid_target_dir = os.path.commonpath([base_path, target_dir]) == base_path

      if not valid_target_dir:
        return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

      if os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

      os.makedirs(os.path.dirname(target_dir), exist_ok=True)

      with open(target_dir, "w") as f:
          f.write(content)

      return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

  except Exception as e:
      return f"Error: {str(e)}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file inside the specified working directory. Creates directories if they do not exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The base directory where the file should be written."
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the file to write within the working directory."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content that should be written to the file."
            )
        },
        required=["working_directory", "file_path", "content"]
    )
)