import os

def process_file_with_error_handling():
    """
    Prompts the user for a filename, reads its content, modifies it,
    and writes the changes to a new file. Handles various file-related errors.
    """
    try:
        # Prompt the user for the filename
        filename = input("Please enter the name of the file you want to process: ")
        
        # Check if the file exists before attempting to open it
        if not os.path.exists(filename):
            raise FileNotFoundError(f"Error: The file '{filename}' was not found.")
            
        # Open and read the content of the file
        with open(filename, 'r') as file:
            content = file.read()
            
        print(f"\nSuccessfully read '{filename}'.")
        
        # Modify the content (e.g., convert to uppercase)
        modified_content = content.upper()
        
        # Create a new filename for the modified content
        new_filename = f"modified_{filename}"
        
        # Write the modified content to the new file
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
            
        print(f"Successfully wrote the modified content to '{new_filename}'.")
        
    except FileNotFoundError as e:
        # Catch and handle the FileNotFoundError specifically
        print(e)
        print("Please make sure the file is in the correct directory and that the name is spelled correctly.")
        
    except IOError as e:
        # Catch other I/O-related errors (e.g., permission issues)
        print(f"An I/O error occurred: {e}")
        print("You may not have the necessary permissions to read or write the file.")
        
    except Exception as e:
        # Catch any other unexpected errors
        print(f"An unexpected error occurred: {e}")

# Run the function
process_file_with_error_handling()