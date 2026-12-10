due = 50
while due > 0:
    coin = int(input("Insert Coin: "))
    if coin in [5, 10, 25]:
        due -= coin
    if due > 0:
        print("Amount due:", due)
print("Change Owed:", (-due))
        
    
