def main():
    x = int(input("What's x ? "))
    y = int(input("What's y ? "))
    opr = int(input("Enter the operation: "))
    match opr:
        case 1: 
            add(x, y)
        case 2:
            mul(x,y)
        case 3:
            div(x, y)
        case _:
            return "No operation exists"

def add(x, y):
    print("sum", x+y)

def mul(x, y):
    print("product", x*y)
    
def div(x, y):
    print("quotient", x/y)

main()