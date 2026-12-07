try:
    # Open sample.txt in read mode using UTF-8 encoding
    with open("sample.txt", "r", encoding="utf-8") as file:
        # Print a heading before displaying the file content
        print("Reading files content :")

        # Read and print the file one line at a time
        for line in file:
            print(line, end="")

except FileNotFoundError:
    # Show a message if sample.txt cannot be found
    print("Error: sample.txt was not found.")