import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # Makes sense.
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, directory))
        # Find the common path
        # using os.path.commonpath()
        valid_target_path = (
            os.path.commonpath([absolute_path, full_path]) == absolute_path
        )

        # Validate it
        # ?? to be done
        # Fullpath contains all the list of items inside this is the directory
        # items_in_dir = os.listdir(full_path)

        if not valid_target_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        for file in os.listdir(full_path):
            print(
                f"{file}: file_size={os.path.getsize(os.path.join(full_path, file))} bytes is_dir={os.path.isdir(os.path.join(full_path, file))}"
            )

        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        # It comes from here!
        return f"Error: Things did not go as planned, error returning {e}"

    return f'Success: "{directory}" is within the working directory'


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

# print(get_files_info("calculator", "."))
# get_files_info("calculator", "pkg")
# print(get_files_info("calculator", "/bin"))
