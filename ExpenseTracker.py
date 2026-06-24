# Expense Tracker Project

expensesList = [] #list of all expenses in form of dictionary
print("Welcome to Expense Tracker : Kharcha kam kiya karo ")

while True:
    print("=====MENU=====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Plese Enter Your Choice : "))
    
#ADD Expense
    if(choice == 1):
        date= input("Date of Expense?: ")
        category = input("Type of Expense?  (Food, Travel, etc...): ")
        description = input("More details: ")
        amount = float(input("Enter the Amount: "))

        expense= {
           "date": date,
           "category": category,
           "description": description,
           "amount": amount
        }
     
        expensesList.append(expense)
        print(" \n DONE bro. Expense is added successfully")

#2. VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expensesList) == 0):
            print("No Expenses Added.")
        else:    
            print("=====your expenses=====")
            count = 1
            for eachexpense in expensesList:
                print(f"{count} -> {eachexpense['date']}, {eachexpense['category']}, {eachexpense['description']}, {eachexpense['amount']} ")
                count = count + 1

#3.View Total Spending
    elif(choice == 3):
     total = 0

     for eachexpense in expensesList:
         total = total + eachexpense["amount"]
    
     print("\n TOTAL EXPENSE =", total)

#4. EXIT
    elif(choice == 4):
        print("Thank You for Using Our System")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")

