import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        # Makes sense.
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, working_directory))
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
            return f'Error: Cannot list "{working_directory}" as it is outside the permitted working directory'
        else:
            return f"This is a valid directory {full_path}"
    except ValueError as e:
        return f"{e} was done ! that is the error !!!"


print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
