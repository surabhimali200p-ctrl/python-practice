#problem1


# n= int(input("enter the number: "))
# def weird(n):
#     i=n*nn
#     if i<=0:
#         return  
#     n= n-1
#     print(i)
#     weird(n)
# print(weird(n))


#problem 2

# n=int(input("enter your weight in kg: "))
# p=int(input("enter your height: "))
# def bmi(n,p):
#     bmi= n/(p*p)
#     if bmi<18.5:
#        print("underweight")
#     elif 18.5<bmi<24.9:
#       print("normal weight")
#     else:
#       print("overweight")
#     print(bmi)
# bmi(n,p)

#problem 3

'''  
   *
  ***
 *****
*******
'''
# n=int(input("enter the number:"))
# for i in range(1,n+1):
#   print(" " * (n-i), end="")
#   print("*" * (2*i-1))
