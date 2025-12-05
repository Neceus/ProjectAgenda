# Compile time errors
# Runtime errors
# Logical errors

    #prin("Hello, World!") # This will cause a NameError
    
    #if True
        #print("This will cause an indentation error.")

    #def divide(a, b):
        #print(a / b)
    #divide(10, 0)  # This will cause a ZeroDivisionError
        #print (a * b)
    #divide(10, 2)  # This will be a logical error

#def division(a, b):
 #   try:
  #      result = a / b
   # except ZeroDivisionError as e: # This will catch division by zero errors
    #    print("Error: Division by zero is not allowed.") # This will print a user-friendly message
     #   print(f"Exception details: {e}") # This will print the exception details
    #else:
     #   print(f"The result is: {result}")
#division(10, 0)  # This will trigger the exception handling
#division(10, 2)  # This will print the correct result

try:
    a = float(input("Enter number A: ")) # This would cause a ValueError if input is not a number without try
    b = float(input("Enter number B: ")) 
    print(a/b)  
except ValueError as ve:
    print("Input error: Please enter valid numbers.")
    print(f"Exception details: {ve}")
except ZeroDivisionError as zde:
    print("Math error: Division by zero is not allowed.")
    print(f"Exception details: {zde}")
except Exception as e:
    print("An unexpected error occurred.")
    print(f"Exception details: {e}")
finally:
    print("Execution completed.")