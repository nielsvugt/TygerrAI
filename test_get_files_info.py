from functions.get_files_info import get_files_info

def run_test(working_dir, directory, label):
    print(label)
    try:
        get_files_info(working_dir, directory)
    except Exception as e:
        print(f"    {e}")
    print()  # blank line for readability


if __name__ == "__main__":
    run_test(
        "calculator",
        ".",
        "Result for current directory:"
    )

    run_test(
        "calculator",
        "pkg",
        "Result for 'pkg' directory:"
    )

    run_test(
        "calculator",
        "/bin",
        "Result for '/bin' directory:"
    )

    run_test(
        "calculator",
        "../",
        "Result for '../' directory:"
    )