def total_calc(bill, tip):
    tip = bill * (tip_percent / 100)   # calculate tip
    total = bill + tip              # total amount = bill + tip
    print("Total amount to pay:", total)

# Example use
bill_amount = float(input("Enter bill amount: "))
tip_percent = float(input("Enter tip percentage: "))
total_calc(bill_amount, tip_percent)