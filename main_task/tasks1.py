#Write that prompts the user to input student marks. The input should be between 0 and 100.Then output the correct grade: 
# A > 79 , B - 60 to 79, C  >49 to 59, D - 40 to 49, E - less 40
#Once you learn functions,revisit this and write this code inside a function.
def student_marks(a):
    if a>79 and a <=100:
        grade='A'
    elif a>=60 and a <=79:
         grade='B'
    elif a>=49 and a<=59:
        grade='C' 
    elif a>=40 and a<=49:
        grade='D'    
    else:
        grade='E'

    
    return grade
result=int(input("enter marks:"))
t=student_marks(result)
print(t)


#Write a program that calculates the total stock in a company from the array/list below if we know that the stock is the last digit in every array/list.

#prods = [[‘omo’,’30kshs’,’300’], [‘milk’,’50kshs’,’200’],[‘bread’,’45kshs’,’359’], [‘coffee’,’5kshs’,’79’]]

#NB: ONCE YOU COPY AND PASTE THE LIST ABOVE,REWRITE THE SINGLE QUOTES AS THE ABOVE LIST WILL GIVE YOU AN ERROR.
prods = [['omo','30 kshs','300'],['milk','50 kshs','200'],['bread','45kshs','359'], ['coffee','5kshs','79']]

total=0
for x in prods:
    stock=int(x[2])
    total=total+stock
print(total)








    