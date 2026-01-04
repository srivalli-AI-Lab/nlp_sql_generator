import os

def load_schema(file_path="data/mortgage.txt"):
    """Load the database schema from a file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Schema file {file_path} not found.")
    with open(file_path, "r") as f:
        return f.read()