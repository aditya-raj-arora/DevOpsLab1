balance = 5000
print(f"Current balance: ${balance}")
try:
    withdrawal = int(input("Enter amount to withdraw: "))
    if withdrawal % 100 != 0:
        print("Error: Amount must be a multiple of 100.")
    elif withdrawal > balance:
        print("Error: Insufficient balance.")
    else:
        balance -= withdrawal
        print(f"Withdrawal successful! Remaining balance: ${balance}")
except ValueError:
    print("Error: Please enter a valid numerical amount.")