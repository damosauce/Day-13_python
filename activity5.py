# Program to append contents of file in another file

# entering the file names
firstfile = open("activity6.txt","r")
secondfile = open("activity6.txt","r")

# printing the contens of the file before appending
print('content of first file before appending -\n', firstfile.read())
print('content of second file before appending - \n', secondfile.read())

# closing the files
firstfile.close()
secondfile.close()

# opening first file in append mode and second file in read mode
firstfile = open("activity6.txt","a")
secondfile = open("activity6.txt","r")

# appending the contents of the second file to the first file
firstfile.write(secondfile.read())

# relocating the cursor of the files at the beginning
firstfile.seek(0)
secondfile.seek(0)

# printing the contents of the files after appendng
print('content of first file after appending - \n', firstfile.read())
print('content of second file after appending - \n', secondfile.read())

# closing the files
firstfile.close()
secondfile.close()
