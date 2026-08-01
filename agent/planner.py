from agent.llm import get_llm
from agent.models import ExecutionPlan


# the user's request and creates an execution plan
# using Structured Output
class Planner:

    def __init__(self):
        self.llm = get_llm().with_structured_output(ExecutionPlan)

    def build_prompt(self, repository_tree: str, user_request: str) -> str:
        return f"""
You are an expert Node.js software engineer.

Repository Structure:
---------------------
{repository_tree}

User Request:
-------------
{user_request}

Your task:

1. Understand the project.
2. Decide the best feature to implement.
3. Identify ONLY the files that should be modified.
4. Create a short implementation plan.

Preserve existing functionality.
Modify as few files as possible.
"""

    def create_plan(self, repository_tree: str, user_request: str):

        prompt = self.build_prompt(
            repository_tree,
            user_request,
        )

        return self.llm.invoke(prompt)