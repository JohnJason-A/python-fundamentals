#swap two variables without temp variables....................(1)
# a, b = 10, 20
# a, b = b, a
# print(a, b)

#check if number is even or odd...........................(2)
# n = 36
# print("even" if n % 2 == 0 else "odd")

#check if string is palindrome...........................(3)
# check = "mada"
# print(check == check[::-1])

#find the factorial of number............................(4)
# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return(n * factorial(n - 1))
# print(factorial(5))

#print the fibonacii sequence up to n terms..............(5)
# def fibonacci(n):
#     a, b = 0, 1
#     for i in range(n+1):
#      print(a, end=" ")
#      a, b = b, a + b
# fibonacci(10)

#print if a number is prime.................................(6)
# def is_prime(n):
#     if n < 2 :
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#         return True
# print(is_prime(60))

#sum of digits of a number................................(7)
# num = 1283949
# print(sum(int(d) for d in str(num)))
