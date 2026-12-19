
print("==================================")
print("       PYTHON DIGITAL BANK")
print("==================================")

balance = 10000
history = []

while True:

    print("\n1. Create a customer account")
    print("2. Customer login")
    print("3. Admin login")
    print("4. Forgot PIN")
    print("5. Exit")

    print("-----------------------------------")

    choice = int(input("Enter your choice: "))

    # CREATE ACCOUNT

    if choice == 1:

        print("\nCREATE CUSTOMER ACCOUNT")

        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        mobile = input("Enter your mobile number: ")

        if mobile.isdigit() and len(mobile) == 10:
            print("Valid mobile number")
        else:
            print("Invalid mobile number")
            continue

        mail = input("Enter your E-mail: ")
        pin = input("Enter your PIN: ")

        print("Account created successfully!")
        print("Welcome", name)

    # CUSTOMER LOGIN

    elif choice == 2:
        
        print("\n===============================")
        print("       CUSTOMER LOG-IN")
        print("================================")

        print("\nCUSTOMER LOGIN")

        acc_no = input("Enter your account number: ")

        if acc_no.isdigit() and len(acc_no) == 16:

            print("Valid account number")

            correct_pin = "123456"
            attempts = 0
            login_success = False

            while attempts < 3:

                pin = input("Enter your PIN: ")

                if pin == correct_pin:

                    print("Login successfully!")
                    login_success = True
                    break

                else:

                    attempts += 1
                    remaining = 3 - attempts

                    print("Wrong PIN")

                    if attempts < 3:
                        print("Attempts remaining:", remaining)
                    else:
                        print("Your account is blocked")

            # CUSTOMER DASHBOARD

            if login_success:

                while True:

                    print("\n================================")
                    print("       CUSTOMER DASHBOARD")
                    print("================================")

                    print("1. Check Balance")
                    print("2. Deposit Money")
                    print("3. Withdraw Money")
                    print("4. Transfer Money")
                    print("5. Transaction History")
                    print("6. Logout")

                    option = int(input("Enter your choice: "))

                    # CHECK BALANCE

                    if option == 1:

                        print("Available Balance:", balance)

                    # DEPOSIT MONEY

                    elif option == 2:

                        amount = int(input("Enter deposit amount: "))

                        if amount > 0:

                            balance += amount

                            history.append({
                                "type": "Deposit",
                                "amount": amount
                            })

                            print("Deposit Successful!")
                            print("New Balance:", balance)

                        else:
                            print("Invalid amount")

                    # WITHDRAW MONEY

                    elif option == 3:

                        amount = int(input("Enter withdraw amount: "))

                        if amount > 0 and amount <= balance:

                            balance -= amount

                            history.append({
                                "type": "Withdraw",
                                "amount": amount
                            })

                            print("Withdraw Successful!")
                            print("Remaining Balance:", balance)

                        else:
                            print("Insufficient balance or invalid amount")

                    # TRANSFER MONEY

                    elif option == 4:

                        receiver = input("Enter receiver account number: ")

                        if receiver.isdigit() and len(receiver) == 16:

                            amount = int(input("Enter transfer amount: "))

                            if amount > 0 and amount <= balance:

                                balance -= amount

                                history.append({
                                    "type": "Transfer",
                                    "receiver": receiver,
                                    "amount": amount
                                })

                                print("Transfer Successful!")
                                print("Remaining Balance:", balance)

                            else:
                                print("Insufficient balance or invalid amount")

                        else:
                            print("Invalid account number")

                    # TRANSACTION HISTORY

                    elif option == 5:

                        print("\n===== TRANSACTION HISTORY =====")

                        if len(history) == 0:

                            print("No transaction found")

                        else:

                            for data in history:

                                print("Type:", data["type"])
                                print("Amount:", data["amount"])

                                if data["type"] == "Transfer":
                                    print("Receiver:", data["receiver"])

                                print("---------------------------")

                    # LOGOUT

                    elif option == 6:

                        print("Logout Successfully!")
                        break

                    else:
                        print("Invalid choice")

        else:

            print("Invalid account number")
            print("Account number must contain exactly 16 digits.")

    # ADMIN LOGIN

    elif choice == 3:

        print("\nADMIN LOGIN")

        admin_id = input("Enter Admin ID: ")
        admin_password = input("Enter Admin Password: ")

        if admin_id == "admin" and admin_password == "1234":

            print("Admin Login Successful!")

            print("Welcome to Admin Dashboard")

        else:
            print("Invalid Admin ID or Password")

    # FORGOT PIN

    elif choice == 4:

        print("\nFORGOT PIN")
        print("Please contact bank admin to reset your PIN.")

    # EXIT

    elif choice == 5:

        print("Thank you for using Python Digital Bank!")
        break

    else:

        print("Invalid choice")
