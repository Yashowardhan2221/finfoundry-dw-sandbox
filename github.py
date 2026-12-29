from pathlib import Path

gitignore_content = """
# Python
__pycache__/
*.py[cod]
*$py.class

# Python testing and cache
.pytest_cache/
.mypy_cache/
.ruff_cache/
.hypothesis/
.coverage
.coverage.*
htmlcov/
.tox/
.nox/

# Python build files
build/
dist/
*.egg-info/
.eggs/
*.egg

# Virtual environments
.venv/
venv/
env/
ENV/

# VS Code
.vscode/
*.code-workspace

# Environment variables
.env
.env.*
!.env.example
!.env.sample

# Operating system
.DS_Store
Thumbs.db
"""

# Create .gitignore in the current directory
gitignore_path = Path.cwd() / ".gitignore"

if gitignore_path.exists():
    print(".gitignore already exists. No changes made.")
else:
    gitignore_path.write_text(
        gitignore_content.strip() + "\n",
        encoding="utf-8"
    )
    print(f"Successfully created: {gitignore_path}")
