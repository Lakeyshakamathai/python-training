#square_number(num)
#prints the square of a number example:square number(4)>16

def square_number (num):
    sq=num*num # num**2
    return (sq)
val=square_number(8)
print(val)
val1 =square_number(5)
print(val1)
val2=square_number(3)
print(val2)
#cube__number(num)print the cube of a number
def cube_number(num):
    sq=num*num*num #num**3
    return(sq)
cb1=cube_number(4) 
print(cb1)
cb2=cube_number(3)
print(cb2) 
cb3=cube_number(7)
print(cb3)
#add_numbers(a,b)
def add_numbers(a,b):
    sum=a+b
    return(sum)
ab=add_numbers(6,7)
print(ab)

#writes python function that checks if a variable password is equal to the string "secret123". if it is print "Access granted"otherwise print "Access denied"
def check_password (password):
    correct='secret123'
    if password==correct:
        ab="Access granted"
    else:
        ab="Access denied"
    return ab

#input
user_input=input("Enter password:")
result=check_password(user_input)
print(result)

