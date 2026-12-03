# Take amount and write interest in the range 5 to 15 into a file
amount = int(input("Enter amount :"))

f = open("interest.txt", "wt")

for intrate in range(5, 16):
    f.write(f"{amount:6} * {intrate:2} =  {amount * intrate // 100:6}\n")

f.close()


