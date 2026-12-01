try:
    num = int(input("Enter a number :"))
    res = 100 / num
    print(res)
except ValueError:
    print('Sorry! Invalid input. Please enter a valid number.')
except ZeroDivisionError:
    print("Sorry! Zero is not a valid input!")




print('The End')