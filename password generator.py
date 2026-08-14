#===============================================
#Project Name : Password Generator
#Created by : Anushka Kanoujiya
#Internship : Codsoft Python
#Description : Generates a random password
#based on the lenght chosen by the user.
#=========================================
#Import required modules
import random
import string

#Keep the program running
while True:
    #Display project heading
    print("=" * 40)
    print("       PASSWORD GENERATOR")
    print("=" * 40)

    #Ask the user for the password length
    length = int(input("Please Enter password length:"))

    #Store all letters , numbers , and special characters
    characters = string.ascii_letters + string.digits + string.punctuation
    #Variable to store the generated password
    password = ""

    #Generate the password
    for i in range(length):
        password += random.choice(characters)

    #Display the generated password
    print("\nGenerated Password:",password)

    #Check password strength
    if length<8:
        print("Password strength : weak")
    elif length<12:
        print("Password strength : Medium")
    else:
        print("Password strength : strong")


    #Ask if the user wants another password
    again= input("\nGenerat another password? (Y/N) : ")
    if again.lower() != "y":
        print("Thank you for using password generator")
        break



