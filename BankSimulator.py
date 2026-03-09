class Account:
    def __init__(self, name, accno, bal):
        self.accno = accno
        self.name = name
        self.bal = bal

    def deposit(self, amount):
        if amount <=0:
            print("\nINVALID INPUT...\n")
        else:
            self.bal += amount
            print("\nAmount deposited...\n")
            self.checkBal()
    
    def withdraw(self, amount):
        if amount >= self.bal:
            print("\nINSUFFICIENT BALANCE\n")
        else:
            self.bal -= amount
            print("\nAmount withdrawn...\n")
            self.checkBal()
    
    def checkBal(self):
        print(f"Available balance: {self.bal}")

    def displayacc(self):
        print("Account number: ",self.accno)
        print("Account holder name: ",self.name)
        print("Available balance: ",self.bal)

n = input(("Enter Your Name: "))
a = int(input("Enter your acc number: "))
b = int(input("Enter acc balance: "))
a1 = Account(n,a,b)



while True:
    print('''\nBank account simulator
        1. Check Balance  
        2. Deposit amount
        3. Withdraw amount
        4. Display Account Info
        5. Exit
        ''')

    opt = int(input("\nEnter your choice: "))

    if opt==1:
        a1.checkBal()
    elif opt==2:
        am = int(input("Enter amount you want to deposit: "))
        a1.deposit(am)
    elif opt==3:
        am = int(input("Enter amount you want to withdraw: "))
        a1.withdraw(am)
    elif opt==4:
        a1.displayacc()
    elif opt==5:
        print("GOODBYEEE....")
        break
    else:
        print("\nINVALID INPUT...")
