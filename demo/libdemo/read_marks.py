# Take rollno and display marks using random access

f = open("marks.dat", "rt")
rollno = int(input("Enter rollno [1-50] :"))
pos = (rollno - 1) * 3
f.seek(pos, 0)  # move from beginning of the file
marks = f.read(3)   # read only 3 chars
print(marks)

f.close()
