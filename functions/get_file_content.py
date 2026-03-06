import os

from google.genai import types

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_directory_abs, file_path))
        if (
            os.path.commonpath([working_directory_abs, target_path])
            != working_directory_abs
        ):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        print(target_path)
        if not os.path.isfile(target_path):
            f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path, "r") as file:
            content = file.read(MAX_CHARS)
            # To check if all file is read
            if file.read(1):
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return content
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
    ),
)
