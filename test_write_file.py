from functions.write_file import write_file
from functions.get_file_content import get_file_content
from config import MAX_CHARS

def run_test(working_directory, file_path, content):
    print('Testing write_file("calculator", "output/test.txt")')
    try:
        result = write_file(
            working_directory,
            file_path,
            content
        )
        print("  Write result:", result)

    except Exception as e:
        print("  Error:", e)

if __name__ == "__main__":
    run_test("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    run_test("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    run_test("calculator", "/tmp/temp.txt", "this should not be allowed")