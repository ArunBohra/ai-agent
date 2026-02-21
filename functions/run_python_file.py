import os
import subprocess


from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    if os.path.isabs(file_path):
        return f'Error: file path: {file_path} must be relative'

    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.abspath(os.path.join(working_dir_abs, file_path))

    if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if target_path[-3:] != '.py':
        return f'Error: "{file_path}" is not a Python file'

    command = ['python', target_path]

    if args is not None:
        command.extend(args)

    try:
        result = subprocess.run(args=command, text=True,
                                timeout=30, capture_output=True)

        if result.returncode != 0:
            return f'Process exited with code {result.returncode}'

        output = ''
        if result.stdout:
            output = f'STDOUT: {result.stdout}'
        elif result.stderr:
            output = f'STDERR: {result.stderr}'

        if output == '':
            return 'No output produced'

        return output

    except Exception as e:
        f'Error: executing Python file: {e}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description=f"Runs a given python file present inside the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to read, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items={"type": types.Type.STRING},
                description="Additional arguments for running the python file.",
            ),
        },
        required=['file_path'],
    ),
)
