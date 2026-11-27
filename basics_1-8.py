#print"hello,  world! <<my lord is true>>"

#print("hello, world! <my lord is true>>")


#swap two variables without temp variables

# a , b = 10, 20
# a, b = b, a
# print(a, b)


#check if number is even or odd

# n= 29
# print("even" if n % 2 == 0 else "odd" )


#check if string is palindrome

# s = "racecar"
# print(s == s[::-1])


#find the factorial of number

# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#        return( n * factorial(n - 1))
# print(factorial(5))



#print the fibonacii sequence up to n terms

# def fibonacci(n):
#     a, b = 0, 1
#     for i in range(n + 1):
#         print(a, end=" ")
#         a, b = b, a + b
# fibonacci(9)

#print if a number is prime

# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % 2 == 0:
#             return False
#         return True
# print(is_prime(8))
#sum of digits of a number

# num = 1283949
# print(sum(int(d) for d in str(num)))
