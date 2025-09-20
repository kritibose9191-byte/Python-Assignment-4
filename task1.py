def read_file(filename):
    try:
        with open(filename, "r") as file:  # Open file in read mode
            for line in file:
                print(line.strip())  # Print each line without extra newlines
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Main execution
if __name__ == "__main__":
    read_file("sample.txt")