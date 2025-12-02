from collections import deque
from datetime import datetime

#=============Data Strcutures==================
#Dictionary to store menu
menu = {
    1: {"name": "Bread", "price": 40, "stock": 50},
    2: {"name": "Cake", "price": 250, "stock": 19},
    3: {"name": "Pastry", "price": 65, "stock": 30},
    4: {"name": "Cookie", "price": 100, "stock": 130},
    5: {"name": "Tiramisu", "price": 155, "stock": 20},
    6: {"name": "Croissant", "price": 70, "stock": 25},
    7: {"name": "Muffin", "price": 55, "stock": 40},
        8: {"name": "Donut", "price": 50, "stock": 35},
    9: {"name": "Cheesecake", "price": 180, "stock": 15},
    10: {"name": "Macaron", "price": 120, "stock": 60},
    11: {"name": "Brownie", "price": 90, "stock": 22},
    12: {"name": "Apple Pie", "price": 150, "stock": 12},
    13: {"name": "Lemon Tart", "price": 130, "stock": 18},
    14: {"name": "Éclair", "price": 95, "stock": 28},
    15: {"name": "Swiss Roll", "price": 160, "stock": 10}
}

#list to store items added to cart
cart=[]
#list to store items removed from cart
undo_stack=[]
#deque to process final, confirmed orders
orders=deque()
#deque to hold all orders waiting for owner confirmation
pending_payments = deque()
#list for storing customers
customers= []


#================Menu Function==========================
def showMenu():   # for owner
    print("\n----------------- M E N U -------------------")
    print(f"{'ID':<5} {'Item':<20} {'Price':>8} {'Stock':>8}")
    print("-" * 45)
    for pid, details in menu.items():
        print(f"{pid:<5} {details['name']:<20} ₹{details['price']:>7.2f} {details['stock']:>8}")
    print("-" * 45 + "\n")

def cust_Show_Menu():   # for customer
    print("\n--------------M E N U -------------")
    print(f"{'ID':<5} {'Item':<20} {'Price':>8}")
    print("-" * 35)
    for pid, details in menu.items():
        print(f"{pid:<5} {details['name']:<20} ₹{details['price']:>7.2f}")
    print("-" * 35 + "\n")


    
#==================Owner Functions=====================
#add items into inventory
def addItem():
    try:
        id = max(menu.keys())+1 if menu else 1
        print("")
        name = input("Enter new item's name : ")
        price = int(input("Enter price of the item : "))
        stock = int(input("Stock Available : "))
        menu[id] = {"name":name, "price":price, "stock":stock}
        print("")
        print("** Item has been successfully added!! **")
        print("")
    except ValueError:
        print("")
        print("Please enter valid input!!")
        print("")

#update the data of the item
def updateItem():
    try:
        showMenu()
        id = int(input("Enter the item ID to update :"))
        if id in menu:
            name = input("Enter new name (leave blank to keep current): ")
            price = input("Enter new price (leave blank to keep current): ")
            stock = input("Stock Available (leave blank to keep current): ")
            if price: menu[id]["price"]=int(price)
            if stock: menu[id]["stock"]=int(stock)
            if name: menu[id]["name"]=name
            print("")
            print("** Item has been successfully updated!! **")
            print("")
        else :
            print("")
            print("** Invalid product ID!! **")
            print("")
    except ValueError:
        print("")
        print("Please enter valid input!!")
        print("")

#remove any item from inventory
def removeItem():
    try:
        showMenu()
        print("")
        id = int(input("Enter the item ID to remove :"))
        if id in menu:
            menu.pop(id)
            print("")
            print("** Item has been successfully removed!! **")
            print("")
        else:
            print("")
            print("** Invalid product ID!! **")
            print("")
    except ValueError:
        print("")
        print("Please enter valid input!!")
        print("")


#viewing customers
def viewCustomers():
    if customers:
        print("")
        print("--------- Registered Customers ----------------")
        for i, c in enumerate(customers, start=1):
            print(f"{i}. Name: {c['name']}")
            print(f"   Phone: {c['phone']}")
            print(f"   Address: {c['address']}")
            print("")
        print("----------------------------------------------")
    else:
        print("")
        print("** No customers yet!! **")
        print("")


#viewing finalized orders
def ordersReceived():
    if not orders:
        print("")
        print("** No finalized orders yet!! **")
        print("")
        return

    print("\n-------- Finalized Orders -----------\n")
    for i, order in enumerate(orders, start=1):
        print(f"Order #{i} : ")
        print(f" Customer Name  : {order['name']}")
        print(f" Phone          : {order['phone']}")
        print(f" Address        : {order['address']}")
        print(f" Payment Type   : {order['payment_type']}")
        print(f" Order Date/Time: {order['order_time']}")
        print(" Items:")
        for item in order["items"]:
            item_id = item["id"]
            quantity = item["quantity"]
            item_name = menu[item_id]["name"]
            print(f"    - {quantity} x {item_name}")
        print(f"  Total Amount  : ₹{order['total_amount']:.2f}")
        print("----------------------------------\n")

# Owner confirms pending orders here
def confirm_payments():
    if not pending_payments:
        print("\n** No pending payments to confirm. **\n")
        return

    print("\n--- Confirm Pending Payments ---")
    while pending_payments:
        order = pending_payments[0] # Look at the first order without removing it
        print("\n----------------------------------")
        print(f"Pending Order for: {order['name']} ({order['payment_type']})")
        print(f"Total Amount: ₹{order['total_amount']:.2f}")
        print(f"Payment Received: ₹{order['total_amount']:.2f}")
        print("Items:")
        for item in order["items"]:
            item_name = menu[item["id"]]["name"]
            print(f"  - {item['quantity']} x {item_name}")
        
        confirm = input("Payment Received? (yes/no/quit): ").lower()

        if confirm in ['yes', 'y']:
            confirmed_order = pending_payments.popleft() 
            
            # --- FIX: Explicitly update status for customer summary ---
            confirmed_order['status'] = 'CONFIRMED' 
            
            # Deduct stock
            for item in confirmed_order['items']:
                item_id = item['id']
                qty = item['quantity']
                
                if qty > menu[item_id]['stock']:
                    print(f"!! FAILED: Not enough stock for {menu[item_id]['name']}. Order for {confirmed_order['name']} cancelled.")
                    # If stock fails, it remains 'PENDING' but is removed from queue. Let's just set to CANCELLED.
                    confirmed_order['status'] = 'STOCK_FAILED'
                    orders.append(confirmed_order) # Keep record of failed order
                    continue 
                
                menu[item_id]['stock'] -= qty
            
            # Order is finalized and added to the 'orders' list.
            orders.append(confirmed_order)
            print(f"** Confirmed. Order for {confirmed_order['name']} has been processed. **")

        elif confirm in ['no', 'n']:
            # If owner rejects, the order is removed and cancelled.
            rejected_order = pending_payments.popleft()
            # --- FIX: Explicitly update status for customer summary ---
            rejected_order['status'] = 'CANCELLED'
            print(f"** Rejected. Order for {rejected_order['name']} has been cancelled. **")
            # Optional: Add rejected order to orders list for tracking, but not stock deduction
            # orders.append(rejected_order) 


        elif confirm == 'quit':
            print("\nExiting payment confirmation...")
            break
        else:
            print("Invalid input. Please enter 'yes', 'no', or 'quit'.")
    
    if not pending_payments:
        print("\n--- All pending payments have been reviewed. ---\n")


#owner's menu function
def ownerMenu():
    while True:
        print("\n******************************")
        print(" FreshBakes  Control  Panel")
        print("   Your bakery, your rules")
        print("******************************\n")
        print("What would you like to manage?")
        print("  1. View Menu")
        print("  2. Add new Item")
        print("  3. Update Item")
        print("  4. Delete Item")
        print("  5. Payment Received Confirmation")
        print("  6. View Finalized Orders")
        print("  7. View Customers")
        print("  8. Go back to Main Menu")
        print("")

        try:
            option_input = input("I would like to : ")
            if not option_input.isdigit():
                print("\nPlease enter a valid number.\n")
                continue
            option = int(option_input)
            
            match option:
                case 1: showMenu()
                case 2: addItem()
                case 3: updateItem()
                case 4: removeItem()
                case 5: confirm_payments()
                case 6: ordersReceived()
                case 7: viewCustomers()
                case 8:
                    print("Returning to main menu...\n")
                    break
                case _: print("Invalid Input! Try Again...")
        except ValueError:
            print("\nPlease enter a valid number.\n")

#==========customer function====================

#customer menu
def customerMenu():
    last_order = None
    while True:
        print("*****************************")
        print("   WELCOME TO FreshBakes....")
        print(" ||Freshly Baked Happiness||")
        print("*****************************")
        print("----------------------------------")
        print("1. Show Menu")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Remove Item from Cart")
        print("5. Checkout")
        print("6. Last Order Summary")
        print("7. Exit to Main Menu")
        print("----------------------------------")

        choice = input("Enter your choice: ")

        match choice:
            case "1": cust_Show_Menu()
            case "2": add_to_cart()
            case "3": view_cart()
            case "4": remove_item()
            case "5":
                result_order = checkout()
                if result_order:
                    # last_order now holds a reference to the dictionary object in pending_payments
                    last_order = result_order 
            case "6":
                if last_order:
                    display_order_summary(last_order)
                else:
                    print("\nNo order summary available yet! Please checkout first.\n")
            case "7":
                print("Exiting to Main Menu...")
                print("")
                break
            case _: print("\n Invalid choice! Please try again.\n")


# Add to cart
def add_to_cart():
    cust_Show_Menu()
    print("-------------------------------------")
    item_input = input("Enter the item name or ID you want to add: ")

    item_id = None
    if item_input.isdigit() and int(item_input) in menu:
        item_id = int(item_input)
    else:
        for pid, details in menu.items():
            if details["name"].lower() == item_input.lower():
                item_id = pid
                break

    if item_id is None:
        print("\nItem not found in menu!\n")
        return

    qty = input("Enter quantity: ")

    if not qty.isdigit() or int(qty) <= 0:
        print("\nPlease enter a quantity greater than 0.\n")
        return

    qty = int(qty)

    if qty > menu[item_id]["stock"]:
        print(f"\nSorry! Only {menu[item_id]['stock']} {menu[item_id]['name']} available in stock.\n")
        return

    cart.append({"id": item_id, "quantity": qty})
    print(f"\nAdded {qty} x {menu[item_id]['name']} to cart!!")
    print("-------------------------------------\n")


# View cart
def view_cart():
    if not cart:
        print("\nYour cart is empty.\n")
        return

    print("\n-----------------------------")
    print("Your Cart:")
    total = sum(menu[item["id"]]["price"] * item["quantity"] for item in cart)
    for item in cart:
        item_name = menu[item["id"]]["name"]
        price = menu[item["id"]]["price"] * item["quantity"]
        print(f" {item_name} x {item['quantity']} = ₹{price:.2f}")

    print(f" Total Amount = ₹{total:.2f}")
    print("----------------------------\n")


# remove item from cart
def remove_item():
    if not cart:
        print("\nCart is already empty. Nothing to remove.\n")
        return

    removed_action = cart.pop()
    item_name = menu[removed_action['id']]['name']
    undo_stack.append(removed_action)
    
    print("\n-------------------------------------")
    print(f"Removed last item: {removed_action['quantity']} x {item_name} from cart.")
    print("-------------------------------------\n")


# checkout
def checkout():
    if not cart:
        print("\nYour cart is empty. Please add items before checkout.\n")
        return None

    total_amount = sum(menu[item["id"]]["price"] * item["quantity"] for item in cart)

    for item in cart:
        if item["quantity"] > menu[item["id"]]["stock"]:
            print(f"\nNot enough stock for {menu[item['id']]['name']}. Available: {menu[item['id']]['stock']}\n")
            return None

    print("\n-------------CHECKOUT--------------------:\n")
    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")
    address = input("Enter your address: ")
    
    customers.append({"name": name, "phone": phone, "address": address})
    print("\nYour information has been saved!!\n")

    print("*** Payment ***")
    print("1. Cash\n2. Card\n3. UPI")
    payment_choice = input("Enter your choice (1-3): ")

    order_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
    
    # Determine the payment type
    if payment_choice == '1':
        payment_type = "Cash"
    elif payment_choice == '2':
        payment_type = "Card"
    elif payment_choice == '3':
        payment_type = "UPI"
    else:
        print("\n*** Invalid payment choice. Order cancelled. ***\n")
        return None

    # Order dictionary is created with PENDING status
    order = {
        "name": name, "phone": phone, "address": address,
        "total_amount": total_amount, "items": cart.copy(),
        "order_time": order_time, "payment_type": payment_type,
        "status": "PENDING" 
    }

    if payment_choice == '1':
        pending_payments.append(order)
        print(f"\nYou chose Cash. Please pay ₹{total_amount:.2f} at delivery.")
        print("Your order has been received and is AWAITING CONFIRMATION from the owner.")
        
    elif payment_choice in ['2', '3']:
        
        input(f"Enter your {payment_type} ID : ")
        confirm = input("Confirm Payment (yes/no): ").lower()
        if confirm not in ["yes", "y"]:
            print("\n*** Payment Cancelled by Customer. Order not placed. ***\n")
            return None
        
        pending_payments.append(order)
        print("\nYour order has been received and is AWAITING PAYMENT CONFIRMATION from the owner.")

    print("Thank you for shopping with us!!")
    print("-------------------------------------------------------\n")
    cart.clear()
    return order


#Order Summary Function
def display_order_summary(order):
    print("\n------------------- Order Summary --------------------")
    print(f"Order Date/Time: {order['order_time']}")
    print("\n--- Your Details ---")
    print(f"Name           : {order['name']}")
    print(f"Phone          : {order['phone']}")
    print(f"Address        : {order['address']}")
    print("\n--- Items Ordered ---")
    for item in order["items"]:
        item_id = item["id"]
        quantity = item["quantity"]
        item_name = menu[item_id]["name"]
        item_price = menu[item_id]["price"]
        line_total = item_price * quantity
        print(f" {item_name:<15} x {quantity:<3} @ ₹{item_price:>5.2f} = ₹{line_total:>7.2f}")
    
    print("\n--- Total & Payment ---")
    print(f"Total Amount   : ₹{order['total_amount']:>7.2f}")
    print(f"Payment Type   : {order['payment_type']}")
    
    # --- FIX: Directly use the updated status field ---
    print(f"Order Status   : {order['status'].upper()}")
        
    print("-------------------------------------------------------")

    
    

#================main function=====================
def main():
    while True:
        print("*****************************")
        print("   WELCOME TO FreshBakes....")
        print(" ||Freshly Baked Happiness||")
        print("*****************************")
        print("")
        print("Who are you?")
        print("  1. Customer")
        print("  2. Owner")
        print("  3. EXIT")
        try:
            role_input = input("Enter your role : ")
            if not role_input.isdigit():
                print("\nPlease enter a number (1, 2, or 3).\n")
                continue
            
            role = int(role_input)

            if role == 1:
                print("")
                customerMenu()
            elif role == 2:
                ownerMenu()
            elif role == 3:
                print("\nThank you! Have a great day....\n")
                break
            else:
                print("\nInvalid Input! Try Again...\n")
        except ValueError:
            print("\nPlease enter a number (1, 2, or 3).\n")

            
#==================calling main function===================
if __name__ == "__main__":
    main()
