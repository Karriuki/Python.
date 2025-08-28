#Read a file (entered by user) and write a modified version to a new file

# 1 ask user for input file name
filename = input("Enter the name of the file to read: ")
# 2 try to open the file and read the file
try:
    with open(filename, 'r') as infile:
        content = infile.read()
    # 3 Modify the content (convert to uppercase)
    modified_cotent = content.upper()
    # 4 write the modified content to a new file (output.txt)
    with open('output.txt', 'w') as outfile:
        outfile.write(modified_cotent)
        print("modified file has been created as output.txt")
except FileNotFoundError:
    print(f"The file {filename} does not exist. Please check the file name and try again.")
except PermissionError:
    print("X Error: Permission denied. You do not have permission to access this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
