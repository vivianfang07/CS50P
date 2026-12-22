amount_due = 50

while amount_due > 0:
    print("Amount Due:", amount_due)
    cent = int(input("Insert Coin: "))

    if cent == 25 or cent == 10 or cent == 5:
        amount_due -= cent

print("Change Owed:", abs(amount_due))
