import os

from google.genai import types


def write_file(working_directory, file_path, content):
    file = None
    try:
        if os.path.isabs(file_path):
            return f'Error: file path: {file_path} must be relative'

        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Make sure all parent dirs are created
        os.makedirs(name='/'.join(target_path.split('/')[:-1]), exist_ok=True)

        file = open(file=target_path, mode="w")
        chars_written = file.write(content)

        return f'Successfully wrote to "{file_path}" ({chars_written} characters written)'

    except Exception as e:
        if type(e) is str and e.startsWith('Error:'):
            return e

        return (
            f'Error: unable to write to the file.\n'
            f'File: "{file_path}"\n'
            f'Details: {str(e)}'
        )


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description=f"Writes given content to a provided file path that should be inside the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to read, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write in the file",
            ),
        },
        required=['file_path', 'content'],
    ),
)
