# Recursion :- When a function calls itself repeatedly

# recursive function 
def show(n):
    if(n == 0):  #base case where we want to stop our loop
        return 
    print(n, end = " ")
    show(n - 1)

show(4)