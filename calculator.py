#==============================================
#Project Name : Simple Calculator
#Created by : Anushka Kanoujiya
#Internship : Codsoft Python Programming
#Description : A Calculator that performs
#additon,subtraction,multiplication,division
#===============================================
#Keep the calculator running
while True:
    print("="*35)
    print("     SIMPLE CALCULATOR")
    print("="*35)


    #Take the first number from the user
    num1=int(input("Please Enter first number:"))
    #Take the second number from the user
    num2=int(input("Please Enter second number:"))
    #Display the available operations
    print("\nChoose an Operation")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    #Take user's choice
    choice=input("Please Enter your choice (1/2/3/4) :")
    #Check if the user selected Addition
    if choice=="1":
        result= num1+num2
        print("The Result is:",result)
    #Check if the user selected Subtraction
    elif choice=="2":
        result= num1-num2
        print("The Result is:",result)
    #Cheack if the user selected Multiplication
    elif choice=="3":
        result= num1*num2
        print("The Result is:",result)
    #Check if the user selected Division
    elif choice=="4":
        #Prevent division by zero
        if num2!=0:
            result=num1/num2
            print("The Result is:",result)
        else:
            print("Error: Division by zero is not allowed.")

    #Execute if the user enters an invalid option
    else:
        print("Invalid Choice! Please run the program again")

    #Ask the user if they want to continue
    again = input("\nDo you want to perform another calculation? (Y/N) : ")
    if again.lower() != "y":
        print("\nThank you for using Simple Calculator !")
        break







 

