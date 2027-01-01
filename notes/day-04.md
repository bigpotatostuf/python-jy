Started File I/O (lecture 6) today
The open() function that is used to read or write into a file has an accessiblity mode 'w', it is used to write in a file but it is dangerous
as it RECREATES the file everytime we use it.

assumptions will break down your code. Depending too much on expecting data to be present in a certain fashion and coding based on that assumption is weak and poor practice. Organizing things in a specific way and addressing them with certain keywords or variables instead of just depending on their postional arrangement makes the code actually robust.Example in the students.py and students.csv files of lecture 6 (FILE I/O)

The open function translates the \n into line separators which are OS dependent, check it out while writing into csv, use newlines