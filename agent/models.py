from pydantic import BaseModel, Field


class ExecutionPlan(BaseModel):
    feature: str = Field(description="Selected feature")

    reason: str = Field(description="Why this feature was selected")

    relevant_files: list[str] = Field(
        description="Files to modify"
    )

    execution_plan: list[str] = Field(
        description="Implementation steps"
    )


class ModifiedFile(BaseModel):
    file_path: str = Field(description="Relative file path")

    explanation: str = Field(
        description="Short explanation of what changed"
    )

    updated_code: str = Field(
        description="Complete updated file content"
    )


class ModificationResult(BaseModel):
    files: list[ModifiedFile]