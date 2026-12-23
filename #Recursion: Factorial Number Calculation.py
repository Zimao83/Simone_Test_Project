#Recursion: Factorial Number Calculation
#The function keeps on calling itself until it reaches the base (i.e. 0) and then returns the result back up the chain of calls. 
def factorial (number_parameter):
    if number_parameter == 0:
        return 1
    else:
        return number_parameter * factorial(number_parameter - 1)
number_parameter = 5
print("The factorial of", number_parameter, "is", factorial(number_parameter))


#Iterative version of Factorial Number Calculation
#The loop multiplies the total by the current number in the loop., without calling itself recursively.
def factorial_loop(number_parameter):
    total = 1
    for r in range(number_parameter, 0, -1):
        total = total * r
    return total
number_parameter = 5
print("The factorial of", number_parameter, "is", factorial_loop(number_parameter))
