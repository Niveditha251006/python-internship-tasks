
import os

# Create a file and write data
try:
    with open("sample.txt", "w") as file:
        file.write("Hello Niveditha!\n")
        file.write("This is your automation project.\n")

    print("File created and written successfully.")

    # Read the file
    with open("sample.txt", "r") as file:
        content = file.read()
        print("\nFile Content:\n", content)

    # Rename the file
    os.rename("sample.txt", "renamed_sample.txt")
    print("File renamed successfully.")

    # Delete the file
    os.remove("renamed_sample.txt")
    print("File deleted successfully.")

except Exception as e:
    print("Error:", e)
