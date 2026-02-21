import os

from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    file = None
    try:
        if os.path.isabs(file_path):
            return f'Error: file path: {file_path} must be relative'

        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        file = open(file=target_path, mode="r", encoding="utf-8")

        content = file.read(MAX_CHARS)

        if file.read(1):
            content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return (
            f'Error: unable to read the file contents.\n'
            f'File: "{file_path}"\n'
            f'Details: {str(e)}'
        )

    finally:
        if file is not None:
            file.close()


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads a given file in a specified directory relative to the working directory, providing the content upto {MAX_CHARS} chars.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to read, relative to the working directory.",
            ),
        },
        required=['file_path'],
    ),
)
