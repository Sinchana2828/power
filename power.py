base = float(input("Enter the base: "))
exponent = int(input("Enter the exponent: "))
result = pow(base, exponent)

if base < 0:
    if exponent % 2 == 0:
        print(f"Result: {result}")
    else:
        print(f"Result: {result}")
else:
    print(f"Result: {result}")
