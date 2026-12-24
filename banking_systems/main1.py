from datetime import datetime

print("==================================")
print("       PYTHON DIGITAL BANK")
print("==================================")

customers = {}
history = []

account_counter = 1000000000000000

while True:

    print("\n1. Create a customer account")
    print("2. Customer login")
    print("3. Admin login")
    print("4. Forgot PIN")
    print("5. Exit")

    print("-----------------------------------")

    choice = input("Enter your choice: ")

    # CREATE ACCOUNT

    if choice == "1":

        print("\nCREATE CUSTOMER ACCOUNT")

        name = input("Enter your name: ")
        age = input("Enter your age: ")
        mobile = input("Enter your mobile number: ")

        if not mobile.isdigit() or len(mobile) != 10:
            print("Invalid mobile number")
            continue

        mail = input("Enter your E-mail: ")
        pin = input("Enter your 4 digit PIN: ")

        if not pin.isdigit() or len(pin) != 4:
            print("Invalid PIN")
            continue

        account_counter += 1
        acc_no = str(account_counter)

        customers[acc_no] = {
            "name": name,
            "age": age,
            "mobile": mobile,
            "mail": mail,
            "pin": pin,
            "balance": 10000,
            "status": "active"
        }

        print("\nAccount created successfully!")
        print("Welcome", name)
        print("Your Account Number:", acc_no)
        print("Your Balance: 10000")

    # CUSTOMER LOGIN

    elif choice == "2":

        print("\n================================")
        print("       CUSTOMER LOGIN")
        print("================================")

        acc_no = input("Enter your account number: ")

        if acc_no in customers:

            if customers[acc_no]["status"] == "active":

                correct_pin = customers[acc_no]["pin"]

                attempts = 0
                login_success = False

                while attempts < 3:

                    pin = input("Enter your PIN: ")

                    if pin == correct_pin:

                        print("Login Successfully!")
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
                            customers[acc_no]["status"] = "blocked"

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

                        option = input("Enter your choice: ")

                        # CHECK BALANCE

                        if option == "1":

                            print("Available Balance:",
                                  customers[acc_no]["balance"])

                        # DEPOSIT MONEY

                        elif option == "2":

                            amount = input("Enter deposit amount: ")

                            if amount.isdigit():

                                amount = int(amount)

                                if amount > 0:

                                    customers[acc_no]["balance"] += amount

                                    history.append({
                                        "type": "Deposit",
                                        "amount": amount,
                                        "account": acc_no,
                                        "date": datetime.now().strftime("%Y-%m-%d")
                                    })

                                    print("Deposit Successful!")
                                    print("New Balance:",
                                          customers[acc_no]["balance"])

                                else:
                                    print("Invalid amount")

                            else:
                                print("Please enter numbers only")

                        # WITHDRAW MONEY

                        elif option == "3":

                            amount = input("Enter withdraw amount: ")

                            if amount.isdigit():

                                amount = int(amount)

                                current_balance = customers[acc_no]["balance"]

                                if amount > 0 and current_balance - amount >= 500:

                                    customers[acc_no]["balance"] -= amount

                                    history.append({
                                        "type": "Withdraw",
                                        "amount": amount,
                                        "account": acc_no,
                                        "date": datetime.now().strftime("%Y-%m-%d")
                                    })

                                    print("Withdraw Successful!")
                                    print("Remaining Balance:",
                                          customers[acc_no]["balance"])

                                else:
                                    print("Insufficient balance or invalid amount")

                            else:
                                print("Please enter numbers only")

                        # TRANSFER MONEY

                        elif option == "4":

                            receiver = input("Enter receiver account number: ")

                            if receiver in customers and receiver != acc_no:

                                if customers[receiver]["status"] == "active":

                                    amount = input("Enter transfer amount: ")

                                    if amount.isdigit():

                                        amount = int(amount)

                                        current_balance = customers[acc_no]["balance"]

                                        if amount > 0 and current_balance - amount >= 500:

                                            customers[acc_no]["balance"] -= amount

                                            customers[receiver]["balance"] += amount

                                            history.append({
                                                "type": "Transfer",
                                                "receiver": receiver,
                                                "amount": amount,
                                                "account": acc_no,
                                                "date": datetime.now().strftime("%Y-%m-%d")
                                            })

                                            print("Transfer Successful!")
                                            print("Remaining Balance:",
                                                  customers[acc_no]["balance"])

                                        else:
                                            print("Transfer not allowed")

                                    else:
                                        print("Please enter numbers only")

                                else:
                                    print("Receiver account is blocked")

                            else:
                                print("Invalid receiver account")

                        # TRANSACTION HISTORY

                        elif option == "5":

                            print("\n===== TRANSACTION HISTORY =====")

                            user_history = [
                                data for data in history
                                if data["account"] == acc_no
                            ]

                            if len(user_history) == 0:

                                print("No transaction found")

                            else:

                                for data in user_history:

                                    print("Type:", data["type"])
                                    print("Amount:", data["amount"])
                                    print("Date:", data["date"])

                                    if data["type"] == "Transfer":
                                        print("Receiver:", data["receiver"])

                                    print("---------------------------")

                        # LOGOUT

                        elif option == "6":

                            print("Logout Successfully!")
                            break

                        else:
                            print("Invalid choice")

            else:

                print("Your Account is Blocked. Contact Admin.")

        else:

            print("Account Not Found")

    # ADMIN LOGIN

    elif choice == "3":

        print("\n================================")
        print("          ADMIN LOGIN")
        print("================================")

        admin_id = input("Enter Admin ID: ")
        admin_password = input("Enter Admin Password: ")

        if admin_id == "admin" and admin_password == "1234":

            print("\nAdmin Login Successful!")

            # ADMIN DASHBOARD

            while True:

                print("\n================================")
                print("          ADMIN PANEL")
                print("================================")

                print("1. View All Customers")
                print("2. Search Customer")
                print("3. Block / Unblock Account")
                print("4. Close Account")
                print("5. Total Customer Balance")
                print("6. Daily Transaction Report")
                print("7. Top 5 Customers by Balance")
                print("8. Monthly Bank Report")
                print("9. Logout")

                print("================================")

                option = input("Enter your choice: ")

                # 1. VIEW ALL CUSTOMERS

                if option == "1":

                    print("\n===== ALL CUSTOMERS =====")

                    if len(customers) == 0:

                        print("No Customers Found")

                    else:

                        for acc, data in customers.items():

                            print("\nAccount:", acc)
                            print("Name:", data["name"])
                            print("Age:", data["age"])
                            print("Mobile:", data["mobile"])
                            print("Balance:", data["balance"])
                            print("Status:", data["status"])
                            print("-----------------------")

                # 2. SEARCH CUSTOMER

                elif option == "2":

                    acc_no = input("Enter Account Number: ")

                    if acc_no in customers:

                        data = customers[acc_no]

                        print("\nCustomer Found!")
                        print("Name:", data["name"])
                        print("Age:", data["age"])
                        print("Mobile:", data["mobile"])
                        print("Email:", data["mail"])
                        print("Balance:", data["balance"])
                        print("Status:", data["status"])

                    else:
                        print("Customer Not Found")

                # 3. BLOCK / UNBLOCK ACCOUNT

                elif option == "3":

                    acc_no = input("Enter Account Number: ")

                    if acc_no in customers:

                        if customers[acc_no]["status"] == "active":

                            customers[acc_no]["status"] = "blocked"

                            print("Account Blocked Successfully!")

                        else:

                            customers[acc_no]["status"] = "active"

                            print("Account Unblocked Successfully!")

                    else:
                        print("Account Not Found")

                # 4. CLOSE ACCOUNT

                elif option == "4":

                    acc_no = input("Enter Account Number: ")

                    if acc_no in customers:

                        if customers[acc_no]["balance"] == 0:

                            confirm = input("Are you sure? yes/no: ")

                            if confirm.lower() == "yes":

                                del customers[acc_no]

                                print("Account Closed Successfully!")

                            else:

                                print("Account Closing Cancelled")

                        else:

                            print("First clear the account balance")

                    else:
                        print("Account Not Found")

                # 5. TOTAL CUSTOMER BALANCE

                elif option == "5":

                    total = 0

                    for data in customers.values():

                        if data["status"] == "active":

                            total += data["balance"]

                    print("\nTotal Customer Balance:", total)

                # 6. DAILY TRANSACTION REPORT

                elif option == "6":

                    today = datetime.now().strftime("%Y-%m-%d")

                    print("\n===== DAILY TRANSACTION REPORT =====")

                    found = False

                    for data in history:

                        if data["date"] == today:

                            print("Type:", data["type"])
                            print("Account:", data["account"])
                            print("Amount:", data["amount"])
                            print("Date:", data["date"])
                            print("-----------------------")

                            found = True

                    if not found:

                        print("No Transactions Today")

                # 7. TOP 5 CUSTOMERS BY BALANCE

                elif option == "7":

                    print("\n===== TOP 5 CUSTOMERS =====")

                    top_customers = sorted(
                        customers.items(),
                        key=lambda x: x[1]["balance"],
                        reverse=True
                    )

                    if len(top_customers) == 0:

                        print("No Customers Found")

                    else:

                        for acc, data in top_customers[:5]:

                            print("Name:", data["name"])
                            print("Account:", acc)
                            print("Balance:", data["balance"])
                            print("-----------------------")

                # 8. MONTHLY BANK REPORT

                elif option == "8":

                    month = datetime.now().strftime("%Y-%m")

                    total_transactions = 0
                    total_deposit = 0
                    total_withdraw = 0
                    total_transfer = 0

                    for data in history:

                        if data["date"].startswith(month):

                            total_transactions += 1

                            if data["type"] == "Deposit":

                                total_deposit += data["amount"]

                            elif data["type"] == "Withdraw":

                                total_withdraw += data["amount"]

                            elif data["type"] == "Transfer":

                                total_transfer += data["amount"]

                    print("\n===== MONTHLY BANK REPORT =====")

                    print("Month:", month)
                    print("Total Transactions:", total_transactions)
                    print("Total Deposit:", total_deposit)
                    print("Total Withdraw:", total_withdraw)
                    print("Total Transfer:", total_transfer)

                # 9. ADMIN LOGOUT

                elif option == "9":

                    print("Admin Logout Successfully!")
                    break

                else:

                    print("Invalid Choice")

        else:

            print("Invalid Admin ID or Password")

    # FORGOT PIN

    elif choice == "4":

        print("-----------------------------------")
        print("           FORGOT PIN")
        print("-----------------------------------")

        acc_no = input("Enter Account Number: ")
        mobile = input("Enter Mobile Number: ")

        if acc_no in customers:

            if customers[acc_no]["mobile"] == mobile:

                new_pin = input("Enter New 4 Digit PIN: ")
                confirm_pin = input("Confirm New PIN: ")

                if len(new_pin) == 4 and new_pin.isdigit():

                    if new_pin == confirm_pin:

                        customers[acc_no]["pin"] = new_pin

                        print("PIN Updated Successfully!")

                    else:
                        print("PIN Does Not Match")

                else:
                    print("Please Enter Valid 4 Digit PIN")

            else:
                print("Wrong Mobile Number")

        else:
            print("Account Not Found")

    # EXIT

    elif choice == "5":

        print("-----------------------------------")
        print("Thank you for using Python Digital Bank!")
        print("Visit Again!")
        print("-----------------------------------")

        break

    else:

        print("Invalid choice")