# Working with files

"""
To access a file, you must first open it. To do so, you can use the open() function, which takes two parameters:
the name of the target file and the mode.
Three modes are available:
r - read mode (the file is opened for reading)
w - write mode (the file is opened for writing, and if a file having the same name exists, it will be erased)
a - append mode (the file is opened for appending, which means that data is only to be added to the existing data in the file)
"""

f = open('input.txt', 'r') # Returns an error as no file called input.txt exists for it to open and read.

"""
The command f.read(n) returns n bytes of data from the file as a string. When the size parameter is omitted, the entire contents of the file will be read and returned.

The command f.readline() takes a single line from the file. Every line (except the last line of file) terminates in a newline character (\n).
To remove this character from the end of a line you have read, use the .strip() method. Note that every time you call .readline() it takes the next line in the file.

The command f.readlines() returns a list containing every line in the file. If you need to obtain a particular line, you can use a list item index, e.g., f.readlines()[2] returns the third line of the file object f
"""

for line in f:
  print line # Another way to loop within the lines in a file.

