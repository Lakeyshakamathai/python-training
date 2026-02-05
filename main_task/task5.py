#ASK 5: Using Python or PHP or Java or Ruby or JavaScript
#Implement a program that takes 3 users  inputs from the terminal or the Browser, and stores them in three variables. Return the largest of the three. Do this without using the the inbuilt max () function!
#The goal of this exercise is to think about some internals that programs normally take care of for us. 
def largest_number(a,b,c):
    if a>b and a>c:
        res=a
    elif b>a and b>c:
        res=b
    else:
        res=c
    return f"{res} is the largest"

num1=input('Enter largest number:')
num2=input('Enter largest number:')
num3=input('Enter largest number:')

num1=int(num1)
num2=int(num2)
num3=int(num3)
result=largest_number(num1,num2,num3)
print(result)