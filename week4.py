def main():
    # Ask user for input filename
    input_file = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(input_file, "r") as file:
            content = file.read()
        
        # Process the content (example: convert to uppercase)
        processed_content = content.upper()

        # Count words
        word_count = len(content.split())

        # Write the processed content and word count to a new file
        output_file = "output.txt"
        with open(output_file, "w") as file:
            file.write("Processed Content:\n")
            file.write(processed_content + "\n\n")
            file.write(f"Word Count: {word_count}\n")

        print(f"Success! The processed content and word count have been saved to '{output_file}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except IOError:
        print(f"Error: The file '{input_file}' could not be read.")

if __name__ == "__main__":
    main()
