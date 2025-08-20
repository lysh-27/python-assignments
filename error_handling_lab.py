# error_handling_lab.py

try:
    # Ask user for filename
    filename = input("Enter the filename to read: ")

    # Try opening the file
    with open(filename, "r") as infile:
        content = infile.read()

    print("\nFile content:")
    print(content)

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
