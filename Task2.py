def write_and_read_file():
	filename = "output.txt"
    	user_input = input("Enter some text to write into the file: ")
    	with open(filename, "w") as file:
        	file.write(user_input + "\n")
    	print("Data written to file.")

    
    	additional_input = input("Enter additional text to append: ")
    	with open(filename, "a") as file:
        	file.write(additional_input + "\n")
    	print("Additional data appended to file.")
	print("\nFinal content of the file:")
    	with open(filename, "r") as file:
        	for line in file:
            		print(line.strip())

if __name__ == "__main__":
    write_and_read_file()