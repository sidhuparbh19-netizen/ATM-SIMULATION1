from Deposit_Money import Deposit_balance
from Withdraw_Money import Withdraw_money
from Display_Balance import Display_balance
from account import print_statement

def ATM_Machine():
    while True:
        
        print("\n1. Display Balance💰")
        print("\n2. Deposit Balance💵")
        print("\n3. Withdraw Balance💲")
        print("\n4. Statement print📝")
        print("\n5. For exit")

        choice=input("Enter the choice: ")

        if choice.isdigit():
            choice=int(choice)
            if choice==1: Display_balance()
            elif choice==2: Deposit_balance()
            elif choice==3: Withdraw_money()
            elif choice==4: print_statement()
            elif choice==5: 
                print("Thanks for coming😊")
                break
            else:
                print("Invalid Choice ❌❌")
                print("Please chosse a valid choice.")
        else:
            print("INVALID CHOICE❌❌")
            print("Please choose a valid choice.")

print("🪙__WElCOME To ATM MACHINE🏧💸__🪙")
ATM_Machine()