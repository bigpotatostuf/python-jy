name = input("What's your name? ").strip().title()
print("hello,",name)
first, last = name.split(" ")
print("hello,",first)

x = float(input("What's x ? "))
y = float(input("What's y ? "))

z = x + y

print(f'{z:.2f}')


