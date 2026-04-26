import account

def Deposit_balance():
    
    amount=int(input("Enter the Deposit amount💵:"))
    account.balance += amount
    
    account.statements.append(f"Deposited Money: {amount}")
    print(f"your amount {amount} is Deposited Succesfully.")