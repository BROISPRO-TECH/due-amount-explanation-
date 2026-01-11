totalamount=int(input("Enter the total amount that is to be payed:    "))
payedamount=int(input("Enter the amount that is to be payed:          "))

due_amount=totalamount-payedamount
if due_amount>0:
    print("Due amount is",due_amount)
elif due_amount==0:
    print("The due amount is 0.Hooray u have completed all the payment")
else:
    print("You have payed more amount the more amount is",abs(due_amount))
