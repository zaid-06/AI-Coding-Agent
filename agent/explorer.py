# Responsible for scanning the repository and generating a
# tree representation that is later used by the Planner.
from pathlib import Path
from typing import List, Dict


class RepositoryExplorer:
    """
    Explores a repository and prepares context for the AI agent.
    """

    IGNORE_DIRS = {
        ".git",
        "node_modules",
        ".venv",
        "__pycache__",
        ".idea",
        ".vscode",
    }

    IMPORTANT_FILES = {
        "package.json",
        "README.md",
        "server.js",
        "app.js",
        "index.js",
    }

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)

    def build_tree(self) -> str:
        """Return a simple tree representation of the repository."""

        lines = []

        def walk(path: Path, indent: str = ""):
            for item in sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower())):

                if item.name in self.IGNORE_DIRS:
                    continue

                lines.append(f"{indent}{item.name}")

                if item.is_dir():
                    walk(item, indent + "    ")

        walk(self.repo_path)

        return "\n".join(lines)

    def find_important_files(self) -> List[str]:
        """Find common entry/config files."""

        files = []

        for file in self.repo_path.rglob("*"):

            if any(part in self.IGNORE_DIRS for part in file.parts):
                continue

            if file.name in self.IMPORTANT_FILES:
                files.append(str(file.relative_to(self.repo_path)))

        return files

    def collect_source_files(self) -> List[str]:
        """Collect source code files."""

        extensions = {
            ".js",
            ".ts",
            ".json",
            ".md",
        }

        result = []

        for file in self.repo_path.rglob("*"):

            if any(part in self.IGNORE_DIRS for part in file.parts):
                continue

            if file.suffix in extensions:
                result.append(str(file.relative_to(self.repo_path)))

        return sorted(result)

    # Returns repository metadata including
    # tree structure and file list.
    def explore(self) -> Dict:
        """Main exploration method."""

        return {
            "repository": self.repo_path.name,
            "tree": self.build_tree(),
            "important_files": self.find_important_files(),
            "source_files": self.collect_source_files(),
        }