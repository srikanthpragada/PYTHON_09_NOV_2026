names = ['Java', 'Python', 'JavaScript', 'C#', 'SQL', 'Kotlin']

f = open("names.txt", "wt")

for name in names:
    f.write(name + "\n")

f.close()

