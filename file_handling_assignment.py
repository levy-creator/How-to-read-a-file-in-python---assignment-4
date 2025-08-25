# File Handling and Exception Handling Assignment

def read_and_modify_file(input_file, output_file):
    try:
        # Open and read the input file
        with open(input_file, "r") as file:
            content = file.read()
        
        # Modify the content (example: make all text uppercase)
        modified_content = content.upper()
        
        # Write the modified content to a new file
        with open(output_file, "w") as file:
            file.write(modified_content)
        
        print(f"✅ Modified content written to '{output_file}' successfully.")
    
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except PermissionError:
        print(f"❌ Error: Permission denied for file '{input_file}'.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


def main():
    # Ask user for the filename
    input_file = input("Enter the name of the file to read: ")
    output_file = "modified_" + input_file  # save with a new name
    
    read_and_modify_file(input_file, output_file)


if __name__ == "__main__":
    main()
