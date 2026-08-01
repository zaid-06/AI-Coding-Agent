# AI Coding Agent

An AI-powered coding agent built with **Python 3.11+**, **LangChain**, and **Google Gemini** that automatically explores an existing codebase, understands a product requirement, generates an execution plan, modifies the required files, and updates the repository with minimal user guidance.

---

## Objective

Build an AI agent that can understand an existing codebase and implement a product requirement with minimal user guidance.

The agent receives the following request:

> Improve the application so users can better organise and search their notes.

Without any additional instructions, the agent:

- Explores the repository
- Understands the project structure
- Identifies relevant files
- Creates an execution plan
- Modifies the codebase
- Writes the updated files
- Generates a summary

---

# Architecture

```
                    User Request
                          │
                          ▼
                Repository Explorer
                          │
                          ▼
                      Planner
              (Structured Output)
                          │
                          ▼
                     Modifier
              (Structured Output)
                          │
                          ▼
                      Writer
                          │
                          ▼
                      Summary
```

---

# Project Structure

```
AI-Coding-Agent
│
├── agent
│   ├── explorer.py
│   ├── planner.py
│   ├── modifier.py
│   ├── writer.py
│   ├── summary.py
│   ├── llm.py
│   ├── models.py
│   └── __init__.py
│
├── node-easy-notes-app
│
├── outputs
│
├── main.py
├── pyproject.toml
└── README.md
```

---

# Workflow

### 1. Repository Exploration

The Explorer recursively scans the repository and builds a tree representation.

It automatically identifies:

- folders
- files
- project structure

No file paths are hardcoded.

---

### 2. Planning

The Planner uses **Gemini 2.5 Flash** with **LangChain Structured Output**.

It generates:

- selected feature
- implementation reason
- relevant files
- execution plan

Structured Output is implemented using **Pydantic**, eliminating manual JSON parsing.

---

### 3. Code Modification

For every relevant file:

- Reads current source code
- Sends execution plan and source code to Gemini
- Generates updated code
- Returns:
  - updated file
  - explanation

---

### 4. Writing

The Writer automatically replaces the original files with the AI-generated code.

---

### 5. Summary

A final report is generated showing:

- selected feature
- modified files
- implementation summary

### Agent Execution

The agent generates code, updates the repository and prints a summary.

![Agent Execution](assets/agent-execution.png)

### Generated Changes

Example of the generated code after modification.

## ![Generated Code](assets/generated-code.png)

# Repository Exploration

The repository is explored dynamically using Python's `pathlib`.

The agent automatically builds a repository tree before making any planning decisions.

This allows the solution to work with different repositories without hardcoding file names.

---

# Technologies Used

- Python 3.11
- LangChain
- Google Gemini 2.5 Flash
- Pydantic
- pathlib

---

# Why Structured Output?

Instead of parsing JSON manually, the Planner and Modifier use **Pydantic Structured Output**.

Benefits:

- Type-safe
- Reliable
- No JSON parsing errors
- Easier validation
- Cleaner architecture

---

# Assumptions

- Repository contains a standard Node.js project.
- Existing project structure should remain unchanged.
- Only the minimum required files are modified.
- Existing functionality must be preserved.

---

# Trade-offs

- Files are modified one at a time to reduce prompt size.
- Repository exploration is filesystem-based rather than AST-based.
- Syntax validation is not included in this implementation.

---

# Future Improvements

- JavaScript syntax validation before writing files
- Automatic backup of modified files
- Git diff generation
- Rollback support
- Multi-file context awareness
- Test execution after modification

---

# How to Run

Install dependencies

```bash
uv sync
```

Run the agent

```bash
uv run main.py
```

---

# Sample Output

```
Repository explored successfully.

Execution Plan generated.

Generating code...

Writing updated files...

Repository updated successfully.

AI Coding Agent Summary generated.
```

---

# Design Principles

- Single Responsibility Principle
- Modular Architecture
- Separation of Concerns
- Structured AI Outputs
- Minimal User Input
- Extensible Design
