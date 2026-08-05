MENU={
    1: {"name": "Carbonara Pasta","price": 5.90},
    2: {"name": "Seafood Pasta","price": 7.90},
    3: {"name": "Black Truffle & Mushroom Pasta","price": 7.90},
    4: {"name": "Aglio Olio Shrimp & Broccoli Pasta","price": 5.90},
    5: {"name": "Bolognese Pasta","price": 4.90},
    6: {"name": "Pasta Alla Norma","price": 5.90},
    7: {"name": "Pesto Genovese Pasta","price": 7.90},
    8: {"name": "Specify Demi Scallop & Spinach Pasta","price": 7.90},
    9: {"name": "Vongole Spicy Tomato Pasta","price": 5.90},
    10: {"name": "Agio Olio Vongole Pasta","price": 5.90},
}

ADDONS = {
    1: {"name": "Spice", "price": 0},
    2: {"name": "Egg","price": 1},
    3: {"name": "Cheese", "price": 1.50},
    4: {"name": "Extra Meat", "price": 2.00},
    5: {"name": "Extra Noodles", "price": 1.50},
    6: {"name": "Free flow drink bar", "price": 2.90},
}

REMOVE = {
    1: {"name": "Garlic"},
    2: {"name": "Onion"},
    3: {"name": "Mushroom"},
    4: {"name": "Broccoli"},
}

# Global variables
orders = []
agree = ("y", "yes")
disagree = ("n", "no", "nil", "none")
valid_input = agree + disagree

print("""
    Are you ordering at 
    1. Kiosk 
    2. Counter
""")

while True:
    orderat = input("Enter your choice: (number '1' or '2') ").strip()
    if not orderat.isdigit():
        print("❌Invalid input, please enter '1' or '2'.")
        continue

    orderat = int(orderat)

    if orderat not in (1, 2):
        print("❌Invalid input, please enter '1' or '2'.")
        continue

    break

def main():
    while True:
        print("""
            Do you want to
            1. Add Order
            2. View Order
            3. Edit Order
            4. Checkout
            5. Exit
            """)

        while True:
            option = input("Enter your choice: (number 1 - 5) ").strip()

            if not option.isdigit():
                print("❌ Please enter number between 1 to 5.")
                continue

            option = int(option)

            if option not in (1, 2, 3, 4, 5):
                print("❌ Please enter number between 1 to 5.")
                continue

            break

        if option == 1:
            add_order()
        elif option == 2:
            view_order()
        elif option == 3:
            edit_order()
        elif option == 4:
            cart()
        elif option == 5:
            print("\nHope to see you again! ")
            break

def menu():
    print(f"{'Welcome to Saizeriya':^55}")
    print("="*55)
    print(f"{'Prices are inclusive of GST':^55}")
    print("="*55)
    for item_id in MENU:
        name = MENU[item_id]["name"]
        price = MENU[item_id]["price"]
        print(f"{item_id:<4} | {name:<40} | ${price:.2f}")
    print("="*55)

def add_order():
    while True:
        menu()
        choice = 0
        while choice not in MENU:
            user_input = input("Enter your order number: ('0' to exit) ").strip()
            if not user_input.isdigit():
                print(f"❌ Invalid input, please enter number between 1-{len(MENU)} or '0' to exit.")
                continue

            user_input = int(user_input)
            if user_input == 0:
                return
            if user_input not in MENU:
                print(f"❌ Invalid input, please enter number between 1-{len(MENU)} or '0' to exit.")
                continue

            choice = user_input
            break

        selected_name = MENU[choice]["name"]
        while True:
            qty = input(f"Enter quantity for {selected_name}: ").strip()
            if not qty.isdigit():
                print("❌ Invalid input, quantity must be a whole number.")
                continue

            qty = int(qty)
            if qty == 0:
                cancel = input("Quantity is 0 ---> cancel this item? (y/n): ").strip().lower()
                while cancel not in valid_input:
                    print("❌ Invalid input, please enter 'y' or 'n'.")
                    cancel = input("Quantity is 0 ---> cancel this item? (y/n): ").strip().lower()

                if cancel in agree:
                    print("Item cancelled")
                    break
                else:
                    continue
            break

        if qty > 0:
            for unit in range(1, qty + 1):
                # Customise each individual item separately
                print(f"\n--- {selected_name}: item #{unit} of {qty} ---")
                custom_details = custom(choice)
                add_order_to_cart(choice, 1, custom_details)

        again = input("Do you want to add another item? (y/n) ").strip().lower()
        while again not in valid_input:
            print("❌ Invalid input, please enter 'y' or 'n'.")
            again = input("Do you want to add another item? (y/n) ").strip().lower()

        if again not in agree:
            return

def add_order_to_cart(choice, qty, custom_details):
    for order in orders:
        if order["item"] == choice and order["custom"] == custom_details:
            # Checks whether the item in the cart is in ordered list and whether
            # they have exact same customisation if yes quantity will increase
            order["qty"] += qty
            print("✅ Added to existing same customised item in cart 🛒")
            return

    orders.append({
        "item": choice,
        "qty": qty,
        "custom": custom_details,
    })
    print("✅ Added to cart 🛒")

def custom(choice, existing_custom=None):
    selected_name = MENU[choice]["name"]

    cfm = input("Do you want to customise your order (y/n)? ").strip().lower()
    while cfm not in valid_input:
        print("❌ Invalid input, please enter 'y' or 'n'.")
        cfm = input("Do you want to customise your order (y/n)? ").strip().lower()

    if cfm in agree:
        print("=" * 15, f" Customising {selected_name} ", "=" * 15)
        custom_details = act1(selected_name, existing_custom)
    else:
        # This item already has a customisation
        if existing_custom is not None:
            custom_details = existing_custom
        else:
            # default_custom is used when ordering new item
            custom_details = default_custom()

    return custom_details

def view_order():
    subtotal = 0
    if len(orders) == 0:
        print("🛒 Your cart is empty, please add your orders. \n")
        return 0

    print("="*18, " CURRENT ORDER ", "="*18)
    for i in range(len(orders)):
        order = orders[i]
        item = MENU[order['item']]
        print(f"\nItem #{i + 1}: {order['qty']} x {MENU[order['item']]['name']}")

        custom_info = order.get("custom", default_custom())
        total = (item["price"] + custom_info["extra"]) * order["qty"]
        subtotal += total

        if custom_info["addons"]:
            print(" - Add-ons:")
            for name, price in custom_info["addons"].items():
                print(f"{name} (+${price:.2f})")

        if custom_info["remove"]:
            print(" - Remove:")
            for ingredient in custom_info["remove"]:
                print(f"{ingredient}")

        print(f" - Item Price: ${total:.2f}")

    print(f"Subtotal: ${subtotal:.2f}")
    print("=" * 55)
    return subtotal

# Add ingredients to order under customization
def add(existing_addon_ids=None):
    if existing_addon_ids is None:
        # If no addons have been passed, create an empty list
        existing_addon_ids = []

    addlist = []
    # Stores the new add-on IDs
    extra = 0
    # Stores the total price of the newly added add-ons

    print("="*25," Add Ons ", "="*25)
    for addon_id in ADDONS:
        name = ADDONS[addon_id]["name"]
        # Get the add-on name using the ID
        price = ADDONS[addon_id]["price"]
        # Get the add-on price using the ID
        if addon_id in existing_addon_ids:
            print(f"{addon_id} has already been added." )
        else:
            print(f"{addon_id:<4} | {name:<30} | ${price:.2f}")
    print("="*55)

    while len(addlist) + len(existing_addon_ids) < len(ADDONS):
        # Ask until all available add-ons have been selected
        addon = input("Add on ingredient (enter '0' to exit): ").strip()

        if not addon.isdigit():
            print(f"❌ Item does not exist, please enter number 1-{len(ADDONS)} or 0 to finish.")
            continue

        addon = int(addon)

        if addon == 0:
            break

        if addon not in ADDONS:
            print(f"❌ Item does not exist, please enter number 1-{len(ADDONS)} or 0 to finish.")
            continue

        addon_name = ADDONS[addon]["name"]
        addon_price = ADDONS[addon]["price"]

        if addon in existing_addon_ids or addon in addlist:
            print(f"⚠️ Please key in another ingredient, {addon_name} has already been added.")
            continue
        else:
            addlist.append(addon)
            extra += addon_price
            print(f"✅ {addon_name} added.")

    if len(addlist) + len(existing_addon_ids) == len(ADDONS):
        print("ALL add-ons have been selected.")

    return addlist, extra

# Remove ingredients from order under customization
def remove(existing_remove=None):
    # If there are no removed items, starts with an empty list
    if existing_remove is None:
        existing_remove = []
    # Store newly removed ingredients?
    removelist = []

    print("="*18, " Remove Ingredients ", "="*18)
    for remove_id in REMOVE:
        name = REMOVE[remove_id]["name"]
        if name in existing_remove:
            print(f"{remove_id:<4} | {name:<30} | Already Removed")
        else:
            print(f"{remove_id:<4} | {name}")

    print("="*55)
    while len(removelist)+len(existing_remove) < len(REMOVE):
        removeitem = input("Remove ingredient (0 to exit): ").strip()
        if not removeitem.isdigit():
            print(f"❌ Item does not exist, please enter number 1-{len(REMOVE)} or 0 to exit.")
            continue

        removeitem = int(removeitem)
        if removeitem == 0:
            break
        if removeitem not in REMOVE:
            print(f"❌ Item does not exist, please enter number 1-{len(REMOVE)} or 0 to exit.")
            continue

        remove_name = REMOVE[removeitem]["name"]
        if remove_name in existing_remove or remove_name in removelist:
            # Checks when the user is trying to remove an ingredient
            print(f"{remove_name}  has already been removed.")
            continue

        removelist.append(remove_name)
        print(f"✅ {remove_name} removed.")

    return removelist

# Creates empty customisation
def default_custom():
    return {
        "addons": {},
        # Stores add-on name as key and its price as value
        "remove": [],
        # List stores the name of ingredients customers want to remove
        "extra": 0
        # Calculates total of prices for addons
    }

# custom_details contain the current customisation of this order
def remove_addon(custom_details):
    if len(custom_details["addons"]) == 0:
        print("No add-ons to remove.")
        return
    print("="*25, " Remove Add-ons ", "="*25)

    count = 1
    for addon in custom_details["addons"]:
        print(f"{count}. {addon}")
        count += 1
    print("="*55)

    while True:
        choice = input("Remove add-on number (0 to exit): ").strip()
        if not choice.isdigit():
            print(f"❌ Item does not exist, please enter number 1-{len(custom_details["addons"])} or 0 to exit.")
            continue

        choice = int(choice)
        if choice == 0:
            return
        if choice < 1 or choice > len(custom_details["addons"]):
            print(f"❌ Item does not exist, please enter number 1-{len(custom_details["addons"])} or 0 to exit.")
            continue
        break

    addon_name = list(custom_details["addons"])[choice - 1]
    # Python list starts from index 0
    # Changes a dictionary into a list of keys
    addon_price = custom_details["addons"][addon_name]

    del custom_details["addons"][addon_name]
    custom_details["extra"] -= addon_price

    print(f"✅ {addon_name} removed.")

def add_back_remove(custom_details):
    if len(custom_details["remove"]) == 0:
        print("No removed ingredients to add back.")
        return

    print("=" * 13, " Add Back Ingredient ", "=" * 13)
    for i in range(len(custom_details["remove"])):
        print(f"{i+1}. {custom_details['remove'][i]}")
    print("=" * 45)

    while True:
        choice = input("Choose ingredient to add back (0 to exit): ").strip()
        if not choice.isdigit():
            print(f"❌ Item does not exist, please enter number 1-{len(custom_details["remove"])} or 0 to exit.")
            continue

        choice = int(choice)
        if choice == 0:
            return
        if choice < 1 or choice > len(custom_details["remove"]):
            print(f"❌ Item does not exist, please enter number 1-{len(custom_details["remove"])} or 0 to exit.")
            continue
        break

    ingredient = custom_details["remove"][choice - 1]
    custom_details["remove"].remove(ingredient)
    print(f"✅ {ingredient} added back.")

def act1(selected_name, existing_custom=None):
    if existing_custom is None:
        # First call: Add a new order
        # No previous customisation, so create an empty one
        custom_details = default_custom()
    else:
        # Second call: Editing an existing order
        # Copy the previous customisation so user can modify it
        custom_details = {
            "addons" : existing_custom["addons"].copy(),
            "remove" : existing_custom["remove"] [:],
            "extra" : existing_custom["extra"]
        }

    while True:
        print(f"\nCurrent customisation for {selected_name}:")
        if custom_details["addons"]:
            print(" - Add-ons:")
            for name, price in custom_details["addons"].items():
                print(f"{name} (+/${price:.2f})")
        else:
            print(" - Add-ons: None")

        if custom_details["remove"]:
            print(" - Remove:")
            for ing in custom_details["remove"]:
                print(f"{ing}")
        else:
            print(" - Remove: None")

        print("""Customisation: 
                1. Add ingredient 
                2. Remove ingredient
                3. Remove add-on
                4. Add back removed ingredient
                (Enter '0' to exit customisation.) """)

        choice = input(f"How would you like to customise for {selected_name}? (number 0-4) ").strip().lower()

        if not choice.isdigit():
            print("❌ Invalid input. Please enter '1', '2', '3', '4' or '0' to exit customisation.")
            continue

        choice = int(choice)

        if choice not in (0, 1, 2, 3, 4):
            print("❌ Invalid input. Please enter '1', '2', '3', '4' or '0' to exit customisation.")
            continue

        if choice == 0:
            return custom_details

        elif choice == 1:
            existing_addon_ids = []
            # Stores the IDs of add-ons that have 4already been added

            for addon_id in ADDONS:
                addon_name = ADDONS[addon_id]["name"]
                # Get the name of current add-on
                if addon_name in custom_details["addons"]:
                    # Check if it has been added
                    existing_addon_ids.append(addon_id)
                    # Save its ID so user cannot input it again

            # custom_details store add-on names, convert existing add-on names into IDs
            addlist, extra_price = add(existing_addon_ids)
            for a in addlist:
                addon_name = ADDONS[a]["name"]
                addon_price = ADDONS[a]["price"]
                custom_details["addons"][addon_name] = addon_price
                custom_details["extra"] += addon_price

        elif choice == 2:
            removelist = remove(custom_details["remove"])
            for rem in removelist:
                if rem not in custom_details["remove"]:
                    custom_details["remove"].append(rem)

        elif choice == 3:
            remove_addon(custom_details)

        elif choice == 4:
            add_back_remove(custom_details)

        again = input("Do you want to customise more? (y/n) ").strip().lower()
        while again not in valid_input:
            print("❌ Invalid input, please enter 'y' or 'n'.")
            again = input("Do you want to customise more? (y/n) ").strip().lower()

        if again not in agree:
            return custom_details

def change_qty(item):
    item_id = orders[item]["item"]
    item_name = MENU[item_id]["name"]

    while True:
        new_qty = input(f"Enter new quantity for {item_name}: ").strip()

        if not new_qty.isdigit():
            print("❌ Invalid option choice. Please enter 1 or 2")
            continue

        new_qty = int(new_qty)
        if new_qty == 0:
            confirm = input("Quantity is 0 ---> remove this item? (y/n) ").strip().lower()

            while confirm not in valid_input:
                print("❌ Invalid input, please enter 'y' or 'n'.")
                confirm = input("Quantity is 0 ---> remove this item? (y/n) ").strip().lower()

            if confirm in agree:
                del orders[item]
                print(f"❌ Removed {item_name} from cart.")
            break

        if new_qty == orders[item]["qty"]:
            print("Quantity unchanged.")
            break

        else:
            orders[item]["qty"] = new_qty
            print(f"✅ Quantity updated to {new_qty}.")
            break

def edit_order():
    while True:
        if len(orders)==0:
            print("🛒 Your cart is empty, please add your orders.")
            return
        view_order()

        while True:
            item_input = input("Edit item #").strip()
            if not item_input.isdigit():
                print(f"❌ Invalid item number, please enter a number between 1-{len(orders)} (press 0 to cancel).")
                continue

            item_input = int(item_input)
            if item_input == 0:
                return
            if item_input < 1 or item_input > len(orders):
                print(f"❌ Invalid item number, please enter a number between 1 and {len(orders)} (press 0 to cancel).")
                continue

            break

        item = int(item_input) -1
        print("""
            1 Re-customise
            2 Change quantity
            3 Delete order
            (Enter '0' to exit customisation.)
            """)

        while True:
            act = input("Enter your choice: (number 0 - 3) ")
            if not act.isdigit():
                print("❌ Invalid input, please enter 1, 2, 3, or '0' to exit customisation.")
                continue

            act = int(act)
            if act == 0:
                return

            if act not in (1,2,3):
                print("❌ Invalid input, please enter 1, 2, 3, or '0' to exit customisation.")
                continue

            break

        if act == 1:
            item_id = orders[item]["item"]
            item_name = MENU[item_id]["name"]
            old_custom = orders[item]["custom"]

            print(f"\nEditing customisation for {item_name}...")
            new_custom = act1(item_name, existing_custom=old_custom)

            if new_custom == old_custom:
                print("No changes made to customisation.")
            else:
                orders[item]["custom"] = new_custom
                for i in range(len(orders)):
                    if i == item:
                        continue

                    if (orders[i]["item"] == orders[item]["item"] and
                            orders[i]["custom"] == orders[item]["custom"]):
                        orders[i]["qty"] += orders[item]["qty"]
                        del orders[item]

                        print("✅ Identical customised items merged.")
                        break

        elif act == 2:
            change_qty(item)

        elif act == 3:
            item_name = MENU[orders[item]["item"]]["name"]
            del orders[item]
            print(f"❌ Removed {item_name} from cart.")

        again = input("Do you want to edit more? (y/n) ").strip().lower()
        while again not in valid_input:
            print("❌ Invalid input, please enter 'y' or 'n'.")
            again = input("Do you want to edit more? (y/n) ").strip().lower()

        if again not in agree:
            return

#check whether customer is eligible for a discount
def is_valid_student_id(student_id):
    return (len(student_id) == 10 and
            student_id.startswith("NYP") and #takes up positions 0,1,2
            student_id[3:9].isdigit() and   #start from 3, end at 8
            student_id[9].isalpha())        #last character must be an alphabet

def is_valid_staff_id(staff_id):
    return (len(staff_id) == 15 and
            staff_id.startswith("NYPSTAFF") and #takes up position 0-7
            staff_id[8:14].isdigit() and    #start from 8, end at 13
            staff_id[14].isalpha())         #last character must be an alphabet

#apply discount to eligible customers
def apply_discount(subtotal):
    discount=0
    avail = input("Are you from NYP? (y/n) ").strip().lower()
    while avail not in valid_input:
        print("❌ Please enter 'y' or 'n'.")
        avail = input("Are you from NYP? (y/n) ").strip().lower()

    if avail in agree:
        while True:
            print("""
                Are you a 
                1. student or 
                2. staff 
                """)

            d = input("Please enter your choice: ").strip()
            if not d.isdigit():
                print("❌ Please enter 1 or 2.")
                continue

            d = int(d)

            if d not in (1, 2):
                print("❌ Please enter 1 or 2.")
                continue
            break

        if d == 1:
            role = "Student"
            rate = 0.10
        else:
            role = "Staff"
            rate = 0.05

        #Counter: staff will verify the physical ID
        if orderat == 2:
            print(f"Please show your {role} card to the staff for verification. ")
            discount = subtotal * rate

        #Kiosk: validating ID string format (up to 3 attempts)
        elif orderat == 1:
            attempts = 0
            while attempts < 3:
                if d == 1:
                    nyp_id = input("Enter your NYP Student ID: ").strip().upper()
                    if is_valid_student_id(nyp_id):
                        discount = subtotal * rate
                        break
                else:
                    nyp_id = input("Enter your NYP Staff ID: ").strip().upper()
                    if is_valid_staff_id(nyp_id):
                        discount = subtotal * rate
                        break
                attempts += 1
                if attempts < 3:
                    print("❌ Invalid format. Please try again.")
                else:
                    print("No more attempts left, no discount will be applied.")

    return discount

#cart summary
def cart():
    if len(orders) == 0:
        print("\n🛒 Your cart is empty — nothing to check out, please add order first. ")
        return

    subtotal = 0
    print("="*15, " CART SUMMARY ", "="*15)

    print("Ordering via:", "Kiosk" if orderat == 1 else "Counter")
    for o in orders:
        item = MENU[o["item"]]
        total = (item["price"] + o["custom"]["extra"]) * o["qty"]
        subtotal += total   #add item total to subtotal

        print(f"\n+ {item['name']} x {o['qty']}")
        custom = o["custom"]
        if custom["addons"]:
            print("Add-ons: ")
            for name, price in custom["addons"].items():
                print(f" - {name}: (+${price:.2f})")

        if custom["remove"]:
            print(" - Remove:")
            for ingredient in custom["remove"]:
                print(f"   {ingredient}")
        print(f"  Item Total Price: ${total:.2f}")

    service_charge = subtotal * 0.10    #10% service charge calculation
    subtotal_sc = subtotal + service_charge #Total including service charge before discount
    disc = apply_discount(subtotal_sc)  #Apply any eligible student/staff discount
    final = subtotal_sc - disc          #Net total due
    gst = (9 / 109) * subtotal          #Extracts 9% inclusive GST from total paid

    print("=" * 45)
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Service Charge: ${service_charge:.2f}")
    print(f"Discount: ${disc:.2f}")
    print(f"Total Due: ${final:.2f}")
    print(f"GST: ${gst:.2f}")
    print("=" * 45)

    while True:
        confirm_checkout = input("Do you want to confirm your order and checkout? (y/n): ").strip().lower()
        if confirm_checkout not in valid_input:
            print("❌ Invalid input, please enter 'y' or 'n'.")
            continue

        if confirm_checkout in disagree:
            print("Checkout cancelled. Returning to main menu.")
            return

        payment(final, disc)    #Proceed to payment
        return

#payment (methods)
def payment(final, disc):
    import random
    status = True

    if len(orders)==0:
        print("🛒 Your cart is empty. Please add items before checking out.")
        return

    while status:
        transaction = ""
        print("""
            Transaction Methods 
            1. PayNow 
            2. Credit Card 
            3. Nets""")

        while True:
            choice = input("Enter your preferred type of payment (1/2/3) (Press '0' to cancel) : ").strip()
            if not choice.isdigit():
                print("❌ Invalid input, please enter '1', '2' or '3' or '0' to cancel.")
                continue

            choice = int(choice)
            if choice not in (0, 1, 2, 3):
                print("❌ Invalid input, please enter '1', '2' or '3' or '0' to cancel.")
                continue

            if choice == 0:
                return

            if choice == 1:
                item = "PayNow"
                print("Please scan the PayNow QR code to pay")
                for r in range(1,5):
                    for c in range(1,5):
                        print("*", end=" ")
                    print()
                print("OR")
                print("Please PayNow to this number 123456789 to pay")
                transaction = random.randint(100000, 999999)

            elif choice == 2:
                item = "Credit Card"

                while True:
                    card = input("Enter last 4 digits of your card: ")
                    #Input validation (strictly 4 digits)
                    if card.isdigit() and len(card) == 4:
                        transaction = f"XXXX-XXXX-XXXX-{card}"
                        break
                    else:
                        print("❌ Invalid Input. please enter exactly 4 digits.")

            else:
                item = "Nets"
                transaction = str(random.randint(100000, 999999))

            print("=" * 17, "Payment via", item, "=" * 17)
            print(f"You've successfully paid {final:.2f}!")
            if choice in (2, 3):
                print(f"Payment reference: {transaction}")

            receipt(item, transaction, final, disc)     #Generate transaction receipt
            status = False
            break
#List of available outlet branches for receipt output
outlets=("Ang Mo Kio", "Bukit Panjang", "Patong Pasir", "Bugis", "Orchard")

#print receipt
import random
def receipt(payment_method, reference_num, final, disc):
    selected_outlet = random.choice(outlets)    #Select a random branch name
    print("="*9, " FINAL TRANSACTION RECEIPT ", "="*9)
    print(f"Outlet Address: {selected_outlet}")
    if orderat == 1:
        order_type = "Kiosk"
    else:
        order_type = "Counter"
    print(f"Order Type: {order_type}")
    print(f"Payment Method: {payment_method}")
    if payment_method != "PayNow":
        print(f"Reference Number: {reference_num}")

    print("="*55)

    subtotal = 0
    for o in orders:
        item = MENU[o["item"]]
        total = (item["price"] + o["custom"]["extra"]) * o["qty"]
        print(f"- {item['name']:<31} x {o['qty']: <2} ${total:.2f}")
        subtotal += total

        custom = o["custom"]
        if custom["addons"]:
            for name in custom["addons"]:
                print(f" (+{name})")

        if custom["remove"]:
            for rem_ing in custom["remove"]:
                print(f" (-{rem_ing})")

    service_charge = subtotal * 0.10
    gst = (9 / 109) * subtotal

    print("=" * 55)
    print(f"Subtotal:                ${subtotal:.2f}")
    print(f"Service Charge (10%):    ${service_charge:.2f}")
    print(f"Discount:               -${disc:.2f}")
    print(f"Total Amount Charged:    ${final:.2f}")
    print(f"GST (9% Included):       ${gst:.2f}")
    print("=" * 55)
    print("Thank you for dining with Saizeriya! Enjoy your food!")
    orders.clear()  #empty global order list for the next transaction

main()