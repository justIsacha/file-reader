def modify_content(content: str) -> str:
    """Example modification: convert text to uppercase"""
    return content.upper()

def main():
    # Ask user for a filename
    filename = input("Enter the name of the file to read: ").strip()

    try:
        # Read the file
        with open(filename, "r", encoding="utf-8") as infile:
            data = infile.read()

        # Modify content
        modified_data = modify_content(data)

        # Create new filename
        new_filename = f"modified_{filename}"

        # Write modified data to new file
        with open(new_filename, "w", encoding="utf-8") as outfile:
            outfile.write(modified_data)

        print(f"File processed successfully! Modified file saved as: {new_filename}")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
