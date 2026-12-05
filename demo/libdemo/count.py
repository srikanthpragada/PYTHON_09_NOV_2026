import re

filename = "story.txt"

try:
    with open(filename, "rt") as f:
        contents = f.read()
except:
    print('Sorry! Could not open file!')
    exit()

words = re.findall(r'\w+', contents)
lines = contents.count("\n")

print(f"No. of lines : {lines}")
print(f"No. of words : {len(words)}")
print(f"No. of chars : {len(contents)}")

