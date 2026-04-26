import account

def Display_balance():
    if account.balance==0:
        print("First Deposit Some Money(💵)")
    else:
        print(f"Your balance is:{account.balance}💸")