import os 
from functions.config import *
from google.genai import types

def get_file_content(working_directory, file_path):
    path = os.path.join(working_directory, file_path)
    if os.path.abspath(path).startswith(os.path.abspath(working_directory)) == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(f.read()) > 0:
                file_content_string += f"[...File {file_path} truncated at {MAX_CHARS} characters]"
        return file_content_string
    except:
        return "Error: file contents could not be read"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)