vehicle = input("Enter vehicle type:")
number = input("Enter vehicle number:")
hours = int(input("Enter parking hours:"))
if vehicle == "Two-wheeler":
    fee = hours * 20
elif vehicle == "Four-wheeler":
    fee = hours * 50
elif vehicle == "Heavy vehicle":
    fee = hours * 100
else:
    fee = 0
    print("Invalid vehicle type")

if fee > 0
    print("Vehicle numbe:",number)
    print("Vehicle type:",vehicle)
    print("Parking Duration:",hours,"hours")
    print("Total Parking Fee:Rs.",fee)