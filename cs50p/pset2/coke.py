due = 50
while due > 0:
    print("Amount due:", due)
    coin = int(input("Insert Coin: "))
    if coin == 25 or coin == 5 or coin == 10:
        due -= coin

print("Change Owed:", (0-due))
        
    
