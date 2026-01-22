import re
password=input("enter a password")
pattern=r"^(?=.*[a-z])(?=.*\d)(?=.*[@#$%^+=!]).{8,}$"
if re.match(pattern,password):
    print("valid password")
else:
    print("Invalid group")