a= int(input("Enter 1st number:"))
b= int(input("Enter 2nd number:"))
c= int(input("Enter 3rd number:"))


if a>b and a>c:
    print(f"Largest number is {a}:")# formatted strings displa variables i strigs

elif b> a and b>c:
    print(f"Largest number is {b}:")

else:
    print(f"Largest number is {c}:")


temp= float(input("Enter temperature in celcius:"))

if temp> 30:
    print("The temperature is too high")

elif temp> 15:
    print("Normal temperature")

else:
    print("Cold temperature")

x= int(input("Enter value of x:"))
y=int(input("Enter value of y:"))

if 10<= x <= 20 and y > 100:
    print("Conditions met")
else:
    print("Conditions not met")


password= input("Enter password: ")
if password== "secret123":
    print("Access granted")
    
else:
    print("Access denied")

Student_score= int(input("Enter student score:"))
attendance= int(input("Enter attendance percentage:"))


if Student_score > 90 and attendance > 80:
    print("Excellent student")

else:
    print("Good score, but attendance needs improvement")

#take inpts from a user seperately.pr

l=int(input("Enter num 1:"))
f=int(input("Enter num2:"))
c=int(input("Enter num3:"))
d=int(input("Enter num4:"))

if l>f and l>c and l>d:
    print(f"Largest of the numbers is {l}")

elif f>l and f>c and f>d:
    print(f"Largest of the numbers {f }")   

elif c>l and c>f and c>d:
    print(f"Largest of the numbers {c} ")

else:
    print(f"Largest of the numbers {d}")