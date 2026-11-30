print("\nFactroial using Recursion")

def fact(n):
    if(n == 0 or n == 1):
     return 1
    else:
       return n * fact(n-1)

factorial = fact(7)
print(7, "factorial is", factorial)

print("\n Calculate sum of first n natural no using recursion")

def naturalno_sum(n):
    if(n == 0):
       return 0
    return naturalno_sum(n-1) + n
 

sum = naturalno_sum(5)
print(sum)