
# Get the first piece of data from the user
first_data = input("Enter data to write: ")

# Write the first piece of data to output.txt
with open("output.txt", "w", encoding="utf-8") as file:
    file.write(first_data + "\n")

# Get additional data from the user
additional_data = input("Enter additional data to append: ")

# Append the additional data to output.txt
with open("output.txt", "a", encoding="utf-8") as file:
    file.write(additional_data + "\n")

# Read and display the final content of the file
with open("output.txt", "r", encoding="utf-8") as file:
    print("\nFinal content of the file:")
    print(file.read(), end="")