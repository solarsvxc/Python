# multiplication 2 interger if result more than 1000 ===> sum of 2 interger
#basic
num1 = int(input("Num1: "))
num2 = int(input("Num2: "))
result = 0
if num1 * num2 > 1000:
        result = num1 + num2
        print(f"Result: {result} ")
else:
        result = num1 * num2
        print(f"Result: {result}")
print("Have a good day ^^")
