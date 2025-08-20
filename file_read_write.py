# file_read_write.py

# Step 1: Open the input file and read content
with open("input.txt", "r") as infile:
    content = infile.read()

# Step 2: Modify content (example: convert to uppercase)
modified_content = content.upper()

# Step 3: Write modified content to new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been read and modified content written to output.txt")
