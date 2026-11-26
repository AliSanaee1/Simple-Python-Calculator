
x=float(input("First Number :"))
op=(input("Operator: "))
y=float(input("Second number: "))

match op:
    case "+":
        z=x+y
        print(z)

    case "-":
        z=x-y
        print(z)
        
    case "*":
        z=x*y
        print(z)
        
    case "/":
        z=x/y
        print(z)
    
    case _:
        print("Invalid operator")



