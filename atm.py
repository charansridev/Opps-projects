class ATM:
    def __init__(self, Account_holder, balance, pin):
        self.Account_holder = Account_holder
        self.__balance = balance
        self.__pin = pin

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}")

    def withdraw(self, amount, pin):
        if pin == self.__pin:
            if self.__balance >= amount:
                self.__balance -= amount
                print(f"Withdrew {amount}")
            else:
                print("Insufficent balance")
        else:
            print("Incorrect pin")

    def check_balance(self, pin):
        if pin == self.__pin:
            print(f"balance: {self.__balance}")


atm = ATM("Rahul", 1000, 1234)
print(atm.__balance)
