import os

# Base project name
project_name = "AI_agent_Notion_Docker_AWS"

# Directory structure
folders = [
    ".github/workflows",
    "agent",
    "api",
    "scripts",
    "static",
    "tools",
    "utils",
]

# Files in root directory
files = [
    # ".gitignore",
    # ".python-version",
    "Dockerfile",
    #"README.md",
    "docker-compose.yml",
    "experiment.ipynb",
    #"main.py",
    #"pyproject.toml",
    #"requirements.txt",
    #"uv.lock",
]

def create_structure():
    # Create base directory
    os.makedirs(project_name, exist_ok=True)

    # Create folders
    for folder in folders:
        path = os.path.join(project_name, folder)
        os.makedirs(path, exist_ok=True)

    # Create files
    for file in files:
        file_path = os.path.join(project_name, file)
        with open(file_path, "w") as f:
            pass  # Creates empty file

    print(f"✅ Project structure '{project_name}' created successfully.")

if __name__ == "__main__":
    create_structure()



## IF You already created folder manually then try this one

import os

folders = [
    ".github/workflows",
    "agent",
    "api",
    "scripts",
    "static",
    "tools",
    "utils",
]

files = [
    ".gitignore",
    ".python-version",
    "Dockerfile",
    "README.md",
    "docker-compose.yml",
    "experiment.ipynb",
    "main.py",
    "pyproject.toml",
    "requirements.txt",
    "uv.lock",
]

def create_structure():
    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    for file in files:
        with open(file, "w") as f:
            pass

    print("✅ Project structure created successfully.")

if __name__ == "__main__":
    create_structure()