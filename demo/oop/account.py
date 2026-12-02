class InvalidAmountError(Exception):
    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return f"Invalid amount : {self.amount}"

class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount

    def __str__(self):
        return f"Insufficient funds for withdraw. Amount to withdraw is {self.amount}, available balance is {self.balance}"

class Account:
    def __init__(self, acc_num: int, cust_name: str, balance: int = 0):
        self.acc_num = acc_num
        self.cust_name = cust_name
        self.balance = balance

    def deposit(self, amount: int = 0):
        if amount > 0:
            self.balance += amount
        else:
            raise InvalidAmountError(amount)

    def withdraw(self, amount: int = 0):
        if amount > 0:
            if self.balance - amount >= 0:
                self.balance -= amount
            else:
                raise InsufficientFundsError(self.balance, amount)
        else:
            raise InvalidAmountError(amount)


    def getbalance(self):
        return self.balance


    def show(self):
        print("Account Number:", self.acc_num)
        print("Customer Name:", self.cust_name)
        print("Balance:", self.balance)

    

a1 = Account(1, "Rossum", 10000)
try:
    a1.deposit(5000)
    a1.withdraw(20000)
except Exception as ex:
    print('Error :',ex)

print(a1.getbalance())
