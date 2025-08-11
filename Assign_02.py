#variables
correctPassword = "secret"
userAttempt = ""
attemptsLeft = "3"
#ASK USER FOR A PASSWORD W/loops
while attemptsLeft > 0 and userAttempt != correctPassword:
    userAttempt = input(f"Enter password (Attempt left:{attemptsLeft})):")
    attemptsLeft -=1
#IF CONDITIONS
if userAttempt == correctPassword:
    print("Access Grandted")
elif userAttempt != correctPassword:
    print("Access Denied!")       
