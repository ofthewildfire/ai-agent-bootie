import os


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    absolute_path = os.path.abspath(working_directory)
    full_path = os.path.normpath(os.path.join(absolute_path, file_path))

    valid_target_path = os.path.commonpath([absolute_path, full_path]) == absolute_path

    if not valid_target_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(full_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
