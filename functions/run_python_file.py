import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, file_path))

        valid_target_path = (
            os.path.commonpath([absolute_path, full_path]) == absolute_path
        )

        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", full_path]

        if args:
            command.extend(args)

        sub_run_result = subprocess.run(  # noqa: PLW1510
            command, cwd=absolute_path, capture_output=True, text=True, timeout=30
        )

        if sub_run_result.returncode != 0:
            return f"Process exited with code {sub_run_result.returncode}"

        if sub_run_result.stdout == "" and sub_run_result.stderr == "":
            return "No output produced"
        else:
            if sub_run_result.stderr:
                return f"STDERR: {sub_run_result.stderr}"
            if sub_run_result.stdout:
                return f"STDOUT: {sub_run_result.stdout}"
    except Exception as e:  # noqa: BLE001
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run the python file and return its content",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the Python file to run",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional command line arguments to pass to script",
                },
            },
            "required": ["file_path"],
        },
    },
}
