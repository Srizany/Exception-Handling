try:
    num1, num2 = eval(input("Enter two numbers, separeted by a coma : "))

    result = num1 / num2
    print("The result is: ", result)

except ZeroDivisionError:
    print("Division by zero is error ! !")

except SyntaxError:
    print("Coma is missing. Enter numbers separeted by coma like this 1, 2")

except:
    print("Wrong input")

else:
    print("No exceptions")

finally:
    print("Thi will execute no matter what")