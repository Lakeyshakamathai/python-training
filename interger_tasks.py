#Convert a float to an integer with an inbuilt function in Python
#temp = 56.8926 to 57
temp=56.8926
print(round(temp))


#Convert the float below to give the results as follows
#temp = 56.8926 to 56.89 

temp=56.8926
print(round(temp,2))

#Convert the float below to give the results as follows
#temp = 56.8926 to 56.893 

temp=56.8926
print(round(temp,3))

#Convert the float below to give the results as follows
#temp=56.8926 to 8.926 
temp=56.8926
temp=str(temp)
print(type(temp))
#slice string
x=temp[3:7]
print(x)
print(x[0])
print(x[1:4])

#concat 
final_temp=x[0]+'.'+x[1:4]
#convert to float
final_temp=float(final_temp)
print(final_temp)

#use string slice and concatenation,but have result as float
#convert temp=56.8926 to 5.6
temp=56.8926
temp=str(temp)
print(type(temp))

l=temp[0:2]
print(l)
print(l[0])
print(l[1])



final_temp=l[0]+'.'+l[1]
final_temp=float(final_temp)
print(final_temp)















