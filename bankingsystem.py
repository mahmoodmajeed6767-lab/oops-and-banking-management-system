# while True:
#     print("="*20 + " Login " + "="*20)
#     username = input("username : ").strip()
#     password = input("password : ").strip()

#     if username == "person" and password == "person123":
#         print("Successfully login")
#         break
#     else:
#         attempts = attempts + 1  # simple tareeqa
#         print("Invalid username or password")  # spelling fix
#     if attempts >= 3:
#         print("Attempts Limit Range Completed!")
#         exit()

# print("="*20 + " Admin Panel " + "="*20)
# import os  

# filename = "banking.txt"


# # if not os.path.exists(filename):
# #     with open(filename, "w") as f:
# #         f.write("1000\n")  # default balance
# #     print("File created with balance 1000")

# while True:
#     print("Press 1: Check Balance")
#     print("Press 2: Deposit Balance")
#     print("Press 3: Withdraw Balance")
#     print("Press 0: Exit")

#     choice = input("choice : ").strip()    

#     if choice == "0":
#         break

#     elif choice == "1":
#         print("Check the balance") 
#         try:
#             with open(filename, "r") as file:
#                 balance = file.read().strip()
#                 print("Current Balance:", balance, "Rs")
#         except:
#             print("Error reading file")
#         input()

#     elif choice == "2":
#         print("Deposit Balance")
#         try:
#             amt = int(input("Enter amount to deposit: "))
#             if amt > 0:
#                 with open(filename, "r") as file:
#                     current = int(file.read().strip())
                
#                 new_balance = current + amt
                
#                 with open(filename, "w") as file:
#                     file.write(str(new_balance))
                
#                 print("Amount deposited. New balance:", new_balance)
#             else:
#                 print("Amount must be positive")
#         except:
#             print("Invalid input")
#         input()

#     elif choice == "3":
#         print("Withdraw Balance")
#         try:
#             amt = int(input("Enter amount to withdraw: "))
            
#             with open(filename, "r") as file:
#                 current = int(file.read().strip())
            
#             if amt <= 0:
#                 print("Invalid amount")
#             elif amt > current:
#                 print("Not enough balance")
#             else:
#                 new_balance = current - amt
#                 with open(filename, "w") as file:
#                     file.write(str(new_balance))
#                 print("Withdrawal successful. New balance:", new_balance) 
#         except:
#             print("Invalid input")
#         input()

#     else:
#         print("Invalid choice")







