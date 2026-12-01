try:
    num = int(input("Enter a number :"))
    res = 100 / num
    print(res)
except Exception as ex:
    print('Error :', ex)

print('The End')
