#
# def divide(a,b):
#   try:
#       print("Program is starting")
#       result = a/b
#       print("The result is ",result)
#   except ZeroDivisionError:
#       print("You cannot make zero division!")
#       print("Program is finished")
#
# divide(10,4)
# divide(5,0)



#
# def readposint():
#   while True:
#       text = input("Enter a positive integer: ")
#       try:
#           n = int(text)
#           if n > 0:
#               return n
#           else:
#             print(n, " is not a positive integer")
#       except ValueError:
#           print(text, " is not a positive integer, try again!")
#
# number = readposint()
#
# print("The number you entered:", number)




#
# def calculate(text):
#   parts = text.split()
#   if len(parts) != 3:
#       return "Hatalı ifade"
#   op = parts[1]
#   try:
#       a = float(parts[0])
#       b = float(parts[2])
#
#       if op == "+":
#           result = a + b
#       elif op == "-":
#           result = a - b
#       elif op == "*":
#           result = a * b
#       elif op == "/":
#           result = a / b
#       else:
#           return "Bilinmeyen İşlem"
#
#
#   except ValueError:
#       return "Not a number"
#   except ZeroDivisionError :
#       return "You cannot divide by zero"
#   return result
#
# while True:
#   text = input("Operation (To quit press q)")
#   if text == "q":
#       break
# print(calculate(text))










#
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def totalCost(prices, cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total += total + quantity * prices[item]
#         except KeyError:
#             print("key is not in cart")
#         except ValueError:
#             print("invalid cart item")
#     return total
#
# print(totalCost(prices, cart))

