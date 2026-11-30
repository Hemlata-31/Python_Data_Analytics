cities =["Indore", "Jaipur", "Pune", "Mumbai", "Bengalore"]
cartoons = ["Shinchan", "Doraemon", "Chota Bheem", "Ninja Hatori", "Ultra-B", "Ben10"]

print("\n WAF to print the length of a list(list is the parameter)")
print("\nPROGRAM 1")

def print_len(cities):
    print("Length of a list cities:-" ,len(cities))

print_len(cities)

print("\n WAF to print the element of a list in a single line")
print("\nPROGRAM 2")

def print_list(list):
    for item in list:
        print(item, end = " ")

print_list(cities)
print()

print("\n WAF to find the factorial of n ")
print("\nPROGRAM 3")

def print_factorial(n):
    fact = 1
    for i in range(1, n+1):
     fact = fact*i
    print(n, "factorial is:",fact)

print_factorial(5)
print_factorial(8)

print("\nWAF to convert USD to INR")
print("\nPROGRAM 4")

def convert(usd):
   inr = usd * 83
   print(usd, "USD =", inr, "INR")

convert(56)
convert(2)

print("\nWAF to find given number is even or odd")
print("\nPROGRAM 5")

def even_odd(n):
   if n % 2 == 0:
       print(n, "is even")
   else:
      print(n, "is odd")

even_odd(7)
even_odd(78)