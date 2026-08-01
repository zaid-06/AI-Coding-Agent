from agent.explorer import RepositoryExplorer
from agent.planner import Planner
from agent.modifier import Modifier
from agent.summary import Summary
from agent.writer import Writer
def main():
    REPO_PATH = "node-easy-notes-app"

# explorer is for scanning the repository and generating a tree
    explorer = RepositoryExplorer(REPO_PATH)

    repo = explorer.explore()



# Planner, the user's request and creates an execution plan using Structured Output
    
    planner = Planner()

    plan = planner.create_plan(
        repository_tree=repo["tree"],
        user_request="Improve the application so users can better organise and search their notes."
    )

    print("=" * 80)
    print("Execution Plan")
    print("=" * 80)

    print(plan)

    print("\n")




# Reads the selected source files and asks the LLM to implement the requested feature while preserving existing functionality

    modifier = Modifier(REPO_PATH)

    modified_files = modifier.modify(plan)

    print("=" * 80)
    print("Modified Files")
    print("=" * 80)

    for file in modified_files:

        print(f"\n📄 {file.file_path}")

        print(f"\n💡 {file.explanation}")

        print("\nUpdated Code Preview:\n")

        print(file.updated_code[:700])

        print("\n" + "=" * 80)



# write in files
    writer = Writer(REPO_PATH)

    writer.write(modified_files)

    print("\n✅ Repository updated successfully!")
    Summary.print(plan, modified_files)


if __name__ == "__main__":
    main()