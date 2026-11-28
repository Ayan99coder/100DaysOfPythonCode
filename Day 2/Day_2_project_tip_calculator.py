print("Welcome to the tip calculator!")
bill = float( input("What was the total bill ? : "))

tip= int(input("how many percent of you want to give as a tip : "))
persons = int(input("how many person : "))

bill_with_tip =tip/100*bill + bill
actuall_bill = bill_with_tip/persons
print(f"this is your bill according to each : {actuall_bill}")