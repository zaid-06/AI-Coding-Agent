from pathlib import Path

from agent.models import ModifiedFile


class Writer:

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)

    def write(self, modified_files: list[ModifiedFile]):

        for file in modified_files:

            full_path = self.repo_path / file.file_path

            print(f"💾 Writing {file.file_path}")

            full_path.write_text(
                file.updated_code,
                encoding="utf-8",
            )