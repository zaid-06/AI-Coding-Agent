from pathlib import Path

from agent.llm import get_llm
from agent.models import ExecutionPlan, ModifiedFile

class Modifier:

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)

        self.llm = get_llm().with_structured_output(
            ModifiedFile
        )

    def _read_file(self, file_path: str) -> str:
        full_path = self.repo_path / file_path

        return full_path.read_text(
            encoding="utf-8"
        )

    def _build_prompt(
        self,
        execution_plan: ExecutionPlan,
        file_path: str,
        file_content: str,
    ) -> str:

        return f"""
You are an expert Node.js developer.

Your task is to modify ONLY THIS FILE.

Current File
============
{file_path}

Selected Feature
================
{execution_plan.feature}

Reason
======
{execution_plan.reason}

Implementation Plan
===================
{chr(10).join(f"- {step}" for step in execution_plan.execution_plan)}

Current File Content
====================

```javascript
{file_content}
1. Modify ONLY this file.
2. Preserve all existing functionality.
3. Do not remove any existing code.
4. Return the COMPLETE updated file.
5. If no changes are required, return the original file unchanged.
6. Do NOT wrap the code inside markdown.
7. explanation should briefly describe the changes made.
"""
    def modify_file(
        self,
        execution_plan: ExecutionPlan,
        file_path: str,
    ) -> ModifiedFile:

        current_code = self._read_file(file_path)

        prompt = self._build_prompt(
            execution_plan=execution_plan,
            file_path=file_path,
            file_content=current_code,
        )

        print(f"🔧 Generating code for {file_path}")

        result = self.llm.invoke(prompt)

        return result

    def modify(
        self,
        execution_plan: ExecutionPlan,
    ) -> list[ModifiedFile]:

        modified_files = []

        for file_path in execution_plan.relevant_files:

            modified = self.modify_file(
                execution_plan,
                file_path,
            )

            modified_files.append(modified)

        return modified_files