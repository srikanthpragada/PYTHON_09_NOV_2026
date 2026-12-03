# Open names.txt and display its contents

f = open("names.txt", "rt")

for line in f.readlines():
    print(line, end = '')

f.close()

