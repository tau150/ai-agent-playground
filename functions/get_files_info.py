
import os
from google.genai import types

def get_files_info(working_directory, directory="."):
  try:
    base_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(base_path, directory))
    valid_target_dir = os.path.commonpath([base_path, target_dir]) == base_path

    if not valid_target_dir:
      return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')


    if not os.path.isdir(target_dir):
      return f'Error: "{directory}" is not a directory'

    list_of_files = os.listdir(target_dir)
    current_directory_desc = "current directory" if directory == "." else f'"{directory}" directory'
    strings_result = [f"Result for {current_directory_desc}:"]

    for file in list_of_files:
      path = os.path.join(target_dir, file)
      size = os.path.getsize(path)
      is_dir = os.path.isdir(path)

      strings_result.append(f"  - {file}: file_size={size} bytes, is_dir={is_dir}")

    return("\n".join(strings_result))
  except Exception as e:
    return f"Error: {str(e)}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)