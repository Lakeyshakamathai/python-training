#Given a list valid_ids = [101, 102, 103] and a variable user_id = 105, write a conditional statement that:
#Prints "Access Granted" if user_id is in valid_ids.
#Prints "Access Denied" if user_id is not in valid_ids.
valid_ids=[101,102,103]
user_id=101

if user_id in valid_ids:
    print("Access granted")
else:
    print("Access denied")


content=['mon','tue','wed','thur','fri']
day='fri'

if day in content:
    print("available")

else:
    print("unavailable")

value=890
if type(value)==int:
    res="integer detected"

elif type(value)==str:
     res="string detected"

else:
    res="unknown type"

print(res)

