# Write 50 random marks into marks.dat

from random import randint

f = open("marks.dat", "wt")

for i in range(50):
    f.write(f"{randint(0, 100):3}")

f.close()
