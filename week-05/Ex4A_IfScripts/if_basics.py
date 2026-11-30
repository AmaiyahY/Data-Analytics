# Starting variables
x = 100
y = 20

# 3A
if x / y == 5:
    print("x divided by y is 5")
    x = 1
else:
    print("are the variables set up correctly?")

# 3B
if x * y == y:
    print("now x times y is y")
    x = 10
else: 
    print(f"Whoops, x equals", x)

# 3C
if x < y:
    print("x is less than y")
    x = x * 2
else:
    print("Uh oh, x is not less than y")

    # 3D
if x > y:
    print("how is x greater than y??")
else:
    print("x is NOT greater than y")

    #3E
print("The final value of x is {x} and the final value of y is {y}")

