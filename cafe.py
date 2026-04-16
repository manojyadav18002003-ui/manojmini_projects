menu = {
    "Burger" : 70,
    "pizza": 100,
    "cold coffee": 60,
    "sandwich": 50,
    "franky": 60,
}
# coustmer greeting
print("welcome to our resturent :")

print( "burger:Rs70\npizza : Rs100\ncold coffee : Rs60\nsandwich : Rs50\nfranky : Rs60")

total_order = 0

item = input("Enter your order here :")
if item in menu:
    total_order += menu[item]
    print(f"your order of {item} has been added to your order")

else:
    print(f"you order {item} is not avialable yet")
    
another_order = input("Do you want another item ?(Yes/ No):")
if another_order == "yes":
    item_2 = input(" enter your another order:")
    if item_2 in menu:
        total_order+= menu[item_2]
        print(f"your oredr of {item_2} has been added to order")
    else:
        print(f"your order of {item_2} is not available")

print(f"the total amount of item to pay is {total_order}")



           