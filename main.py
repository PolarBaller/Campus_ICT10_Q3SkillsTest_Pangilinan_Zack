from pyscript import document
from pyscript import window 

def checkPassword(event=None):

    password = document.getElementById("password").value

    hasLetter = False
    hasNumber = False

    for char in password:
        if char.isalpha():
            hasLetter = True
        if char.isdigit():
            hasNumber = True

    if len(password) < 10:
        document.getElementById("result").innerHTML = "Password must be at least 10 characters long."

    elif not hasLetter:
        document.getElementById("result").innerHTML = "Password must contain at least one letter." 
    elif not hasNumber:
        document.getElementById("result").innerHTML = "Password must contain at least one number."  
    else:
        document.getElementById("result").innerHTML = "Account successfully created!"



window.checkPassword = checkPassword