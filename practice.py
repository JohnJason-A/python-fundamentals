a, b = 10, 20
a, b = b, a
print(a, b)

n = 29
print("even" if n % 2 == 0 else "odd")

def factorial(n):
    if n == 0:
       return 1
    else :
          return (n * factorial(n - 1))
print(factorial(5))

check = "madam"
print(check == check[::-1])

def fibonacci(n):
    a, b = 0, 1
    for i in range(n + 1):
        print(a, end=" ")
        a, b = b, a + b

def is_prime(n):
    if n < 2:
       return False
    for i in range(2, int(n ** 0.5 + 1)):
        if n % 2 == 0:
          return "not prime"
        else :
            return "prime"
print(is_prime(7))


n = 123456789098
print(sum(int(d) for d in str(n)))