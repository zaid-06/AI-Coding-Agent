class Summary:

    @staticmethod
    def print(plan, modified_files):

        print("\n" + "="*60)
        print("AI Coding Agent Summary")
        print("="*60)

        print(f"\nFeature:")
        print(f"✓ {plan.feature}")

        print("\nFiles Modified:")

        for file in modified_files:
            print(f"✓ {file.file_path}")

        print("\nChanges:")

        for file in modified_files:
            print(f"✓ {file.explanation}")

        print("\nRepository updated successfully.")