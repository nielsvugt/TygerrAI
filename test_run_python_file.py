from functions.write_file import write_file
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from config import MAX_CHARS

def run_test(working_directory, file_path, args=None):
    try:
        result = run_python_file(
            working_directory,
            file_path,
            args=None
        )
        print("  Write result:", result)

    except Exception as e:
        print("  Error:", e)

if __name__ == "__main__":
    run_test("calculator", "main.py")
    run_test("calculator", "tests.py")
    run_test("calculator", "../main.py")
    run_test("calculator", "nonexistent.py")
    run_test("calculator", "lorem.txt") 

