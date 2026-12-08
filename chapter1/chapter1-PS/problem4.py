import os

# spcifiy the path of directory you want to list
directory_path = "/New folder"

# use the os module to list files and directories
contents = os.listdir(directory_path)

# print the contents of the directories
print(f"Contents of '{directory_path}':")
for item in contents:
    print(item)
#with the help of chatgpt we wride a code to list all files in a directory
#we make the 4 comments 