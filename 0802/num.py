# import num as np
# # 1D array
# arr1 = np.array([1,2,3,4,5])
# print(arr1)
 
# def greet(name="Guest"):
#     print("Hello,", name)
# greet()    
# greet('yugendhar')

# def greet_user(yugendhar):
#     print("Hello",yugendhar)
# #calling fucntion with argument
# greet_user ("hero")
    

# def add (a,b):
#     print("Sum is", a+b)
# add(5,10)

# def introduce (name,age):
#     print(f"My name is {name} and Iam {age} years old.")
# introduce (age=18,name="hero")

# def greet (name = "Guest"):
#     print("Hello,",name)
# greet()
# greet("yugendhar")


# def mul_numbers(a,b):
#     print("multiplication of a an b is", a*b)
# mul_numbers(a = int(input("a is :")),b = int(input("b is :")))

# def check_number(num):
#     if num% 2 == 0:
#         print("num ids even")
#     else:
#         print("num is odd")
# check_number(num = int(input("enter value of num :")))


# def largest_ofthree(a,b,c):
#     if a > b :
#         print("a is greater than b")
#     elif  b>c:
#         print("b is greater than c")
#     elif  a > c :
#         print("a is greater than c")
#     else:
#         print(" c is greater that a, b")
# largest_ofthree( a = int(input( )))

#  #The function should return the factorial of n
n1=int(input("enter number"))
def factorial(n):
    results = 1
    for i in range(1, n + 1):
        result*=i
    return result
print(factorial(n1))


# # reverse_string(s)
#str=input("enter string")
#def reverse  