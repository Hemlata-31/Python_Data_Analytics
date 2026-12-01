# File I/O:- Python can be used to perform operations on a file. (read and write data)
# text files:- .txt, .docx, .log, etc
# binary files:- .mp4, .mov, .png, .jpeg etc.

# OPEN, read, close files
# r = reading, w = writing and truncating, x = new file and open it for writing
# a = open for writing and appending to the end 
# b = binary mode, t = text mode(by default), + = open a disk file for reading and writing
f = open("Python_Basics\Day 8\sample.txt", "r") 
# data = f.read() read entire line
# print(data)
# print(type(data))

line1 = f.readline()#read one line at a time
print(line1)

line2 = f.readline()
print(line2)
f.close()

f1 = open("Python_Basics\Day 8\sample.txt", "r+")

f1.write("Today is Day 8 of my python learning")
f1.close()