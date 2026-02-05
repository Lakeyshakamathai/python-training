2.# Write a program that:
# = > Takes the user's credit score and annual income as input.
# =>If the credit score is above 700, check if the income is above 50,000:
# =>If both conditions are met, print "Loan approved."
# =>If only the credit score is high, print "Income requirement not met."
# =>If the credit score is below 700, print "Credit score too low."

credit=float(input("Enter credit score:"))
income=float(input("Enter annual income:"))
if credit>700:
    if income>50000:
        print ("loan approved")
    else:
        print("income requirement not met")
else:
    print("credit score too low") 


#Write a program that:
# Takes a transaction amount and account type ("Standard" or "Premium") as input.
#If the account type is "Standard":
#Check if the amount is above 500:
#If it is, print "Transaction exceeds the limit for Standard accounts."
#If not, print "Transaction approved."
#If the account type is "Premium":
#heck if the amount is above 1,000:
#If it is, print "Transaction exceeds the limit for Premium accounts."
#If not, print "Transaction approved."

Account_type=(input("Enter account type standard/premium:"))
Amount=float(input("Enter amount:"))

if Account_type == "standard":
    if Amount >500:
      print("Transaction exceeds the limit for standard accounts.")
    else:
        print("Transaction approved")
elif Account_type == "premium":
    if Amount> 1000:
        print("Transaction exceeds the limit for premium accounts")
    else:
        print("Transaction approved")

else:
    print("Invalid account")
        


