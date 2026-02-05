#.Assume start_date = '2024-01-01' and end_date = '2024-12-31'. Write a conditional statement that checks:
#If start_date comes before end_date, print "Valid period",
#If start_date is after end_date, print "Invalid period".
#If both dates are the same, print "One-day period".

start_date =('2024-01-01')
end_date = ('2024-12-31')
if start_date < end_date:
    print("valid period")
elif start_date > end_date:
    print ("Invalid period")
else:
    print("one day period")

#Given two strings str1 and str2, write a conditional statement that checks:
#If str1 is longer than str2, print "str1 is longer".
#If str2 is longer than str1, print "str2 is longer".
#If both have equal length, print "Both are of equal length".

str1=input("Enter lonnger number")
str2=input("Enter longer number")
str1=len(str1)
str2=len(str2)

if str1 > str2:
    print("str1 is longer")
elif str2 >str1 :
    print("str2 is longer")
else:
    print("Both are of equal length")


#Given x = 7 and y = 14, write nested conditional statements that print:
#"x and y are both even" if both x and y are even numbers.
#"Only y is even" if only y is even.
#"Neither x nor y are even" if both are odd.
x=7
y=14

if x % 2 == 0:
    if y % 2 == 0:
        print("x and y are both even")
else:
    if y % 2 == 0:
        print("Only y is even")
    else:
        print("Neither x nor y are even")

print("answer")


