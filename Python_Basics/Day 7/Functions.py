# Functions are an block of statements that perform a specific task take some input and retirn output
# defined using:- def func_name(param 1, param 2):  # some work return value
# function call:- func_name(arg 1, arg 2)
# use to remove redundancy

# Function Definition
def cal_sum(a, b):
    # return a + b
    sum = a + b
    print(sum)
    return sum

# Function Calling
cal_sum(2,5)
cal_sum(5, 25)
cal_sum(56, 100)
# sum = cal_sum(1, 5) print(sum)

print("\nNon- Parameterized")
# non-parameterixed function
def print_hello():
    print("Hello")

output= print_hello()
print(output) #it gives none because function is not returning any value

print("\n Average:-")

# Average
def cal_avg(a, b, c):
    sum = a+b+c
    avg = sum / 3
    print(avg)
    return avg

cal_avg(63,90,89)

print("\nBuilt-in Functions:- print(), len(), type(), range()")

print("Have a good day!", end="$") #sep = " "
print("Hello!!") #end = "\n"

print("\nDefault Parameters:- Assigning an default value to parameter, which is used when no argument is passes")

def cal_prod(a = 1, b = 2):
    print(a*b)
    return a*b

cal_prod()