from functions.get_file_content import get_file_content
from config import MAX_CHARS

def run_test(working_dir, file_path):
    print(f'Testing get_file_content("{working_dir}", "{file_path}"):')

    try:
        content = get_file_content(working_dir, file_path)
        #content_length = len(content)
        truncated = content.endswith(f'[...File "{file_path}" truncated at {MAX_CHARS} characters]')

        print(f" Content: {content}")
        #print(f"  Content length: {content_length}")
        print(f"  Truncated properly: {truncated}")

    except Exception as e:
        print(f"  Error: {e}")

    print()  # Blank line for readability

if __name__ == "__main__":
    #run_test("calculator", "lorem.txt")
    run_test("calculator", "main.py")
    run_test("calculator", "pkg/calculator.py")
    run_test("calculator", "/bin/cat") 
    run_test("calculator", "pkg/does_not_exist.py")