
# score=0

# print("the direction of electric field is from")
# a1=str(input("enter your answer:"))
# if a1.lower()=="positive charge to negative charge":
#     print("thats correct!")
#     score +=1
# else:
#     print("wrong!")
#     exit

# print("Capcitance is the ratio of:")
# a1=str(input("enter your answer:"))
# if a1.lower()=="charge and volt":
#     print("thats correct!")
#     score +=1
# else:
#     print("wrong!")
#     exit

# print("Flux is:")
# a1=str(input("enter your answer:"))
# if a1.lower()=="number of field lines":
#     print("thats correct!")
#     score +=1
# else:
#     print("wrong!")
#     exit


# print("Scalar product is also called:")
# a1=str(input("enter your answer:"))
# if a1.lower()=="dot product":
#     print("thats correct!")
#     score +=1
# else:
#     print("wrong!")
#     exit

# print("The horizontal component of a vector is in terms of")
# a1=str(input("enter your answer:"))
# if a1.lower()=="cosine of the angle":
#     print("thats correct!")
#     score +=1
# else:
#     print("wrong!")
#     exit

# print("Quiz completed!!")
# print(f"Your score is {score}/5)

amount=0
l=["1.Money spent"
   ,"2.Money earnt"
   ,"3.View balance"
   ,"4. exit"]
print(l)
while True:
    c=int(input("WHAT DO YOU WANNA VIEW: "))
    if c==1:
        e=int(input("enter the amount you spent: "))
        amount= amount- e
    elif c==2:
        e=int(input("enter the amount you earnt: "))
        amount= amount+ e
    elif c==3:
        print(amount)
    else:
        break
