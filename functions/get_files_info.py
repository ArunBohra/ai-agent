import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath(
            [working_dir_abs, target_dir]) == working_dir_abs

        if valid_target_dir is False:
            return f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory"

        if os.path.isdir(target_dir) is False:
            return f"Error: \"{directory}\" is not a directory"

        content_details = ""
        dir_items = os.listdir(target_dir)

        for item in dir_items:
            item_path = os.path.join(target_dir, item)

            size = os.path.getsize(item_path)
            if os.path.isdir(item_path):
                content_details += f"- {item}: file_size={size} bytes, is_dir=True\n"
            else:
                content_details += f"- {item}: file_size={size} bytes, is_dir=False\n"

        return content_details
    except Exception as e:
        return f"Error listing files: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself). To provide the root directory, use '.'",
            ),
        },
        required=['directory']
    ),
)
