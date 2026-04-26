import account

def Withdraw_money():
    if account.balance==0:
        print("First Deposit some money")
    else:
        amount=int(input("Enter the withdrawl amount💸:"))
        account.balance -= amount
        account.statements.append(f"Withdrawl money {amount}")
        print(f"Your {amount} is Withdraw Succesfully.")