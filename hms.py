# HOTEL MANAGEMENT SYSTEM

# MODULE 1 : ERROR HANDLING

#  INTEGER HANDLING
def get_integer(prompt):
    value = input(prompt)
    if value.isdigit():
        return int(value)
    print("Invalid input. Please Enter Numeric Values Only.")
    return None


# TEXT HANDLING
def get_text(prompt):
    value = input(prompt)
    if value.replace(" ", "").isalpha():
        return value
    print("Invalid input. Please Enter Alphabets only.")
    return None


# MOBILE NUMBER HANDLING
def get_mobile(prompt):
    value = input(prompt)
    if value.isdigit() and len(value) == 10:
        return value
    print("Invalid Input. Please Enter 10 digits mobile number.")
    return None



# MODULE 2 : LOGIN & DASHBOARD

# Users Dictionary
users = {
"admin": {"password": "admin123","role": "Administrator"},
    "reception": {"password": "reception123","role": "Reception"},
    "kitchen": {"password": "kitchen123","role": "Kitchen"},
    "housekeeping": {"password": "housekeeping123","role": "Housekeeping"},
    "manager": {"password": "manager123","role": "Manager"}
}


# LOGIN
def login():
    print("\nLOGIN","\n")

    username = input("Enter Username : ")
    password = input("Enter Password : ")

    if username in users:
        if users[username]["password"] == password:
            print("\nLogin Successful.")
            return users[username]["role"]
    print("\nInvalid Username or Password.")
    return None


# ADMIN DASHBOARD
def admin_dashboard():
    while True:
        print("\nADMIN DASHBOARD","\n")

        print("1 Employee Management.")
        print("2 Customer Management.")
        print("3 Room Management.")
        print("4 Food Orders.")
        print("5 Billing.")
        print("6 Cleaning Tasks.")
        print("7 Reports.")        
        print("8 Logout.")

        choice = input("Enter Choice : ")
        if choice == "1":
            employee_menu_dashboard()
        elif choice == "2":
            customer_menu_dashboard()
        elif choice == "3":
            room_menu_dashboard()
        elif choice == "4":
            food_menu_dashboard()
        elif choice == "5":
            billing_menu_dashboard()
        elif choice == "6":
            housekeeping_menu_dashboard()
        elif choice == "7":
            reports_menu_dashboard()
        elif choice == "8":
            print("Logged Out Successfully.")
            break
        else:
            print("Invalid Choice.")


# RECEPTION DASHBOARD
def reception_dashboard():
    while True:
        print("\nRECEPTION DASHBOARD","\n")

        print("1 Customer Management.")
        print("2 Room Management.")
        print("3 Billing.")
        print("4 Logout.")

        choice = input("Enter Choice : ")
        if choice == "1":
            customer_menu_dashboard()
        elif choice == "2":
            room_menu_dashboard()
        elif choice == "3":
            billing_menu_dashboard()
        elif choice == "4":
            print("Logged Out Successfully.")
            break
        else:
            print("Invalid Choice.")


# KITCHEN DASHBOARD
def kitchen_dashboard():
    while True:
        print("\nKITCHEN DASHBOARD","\n")

        print("1 Food Orders.")
        print("2 Logout.")

        choice = input("Enter Choice : ")
        if choice == "1":
            food_menu_dashboard()
        elif choice == "2":
            print("Logged Out Successfully.")
            break
        else:
            print("Invalid Choice.")


# HOUSEKEEPING DASHBOARD
def housekeeping_dashboard():
    while True:
        print("\nHOUSEKEEPING DASHBOARD","\n")

        print("1 Cleaning Tasks.")
        print("2 Logout.")

        choice = input("Enter Choice : ")
        if choice == "1":
            housekeeping_menu_dashboard()
        elif choice == "2":
            print("Logged Out Successfully.")
            break
        else:
            print("Invalid Choice.")


# MANAGER DASHBOARD
def manager_dashboard():
    while True:
        print("\nMANAGER DASHBOARD","\n")

        print("1 Reports.")
        print("2 Logout.")

        choice = input("Enter Choice : ")
        if choice == "1":
            reports_menu_dashboard()
        elif choice == "2":
            print("Logged Out Successfully.")
            break
        else:
            print("Invalid Choice.")



# MODULE 3 : CUSTOMER MANAGEMENT

# Customer Dictionary
customers = {}

# Starting Customer ID
customer_id = 1551

# REGISTER CUSTOMER
def register_customer():
    global customer_id

    print("\nREGISTER CUSTOMER","\n")

    name = get_text("Enter Customer Name : ")
    if name is None:
        return
    age = get_integer("Enter Age : ")
    if age is None:
        return
    elif age == 0:
        print("Invalid Input. 0 Not Acceptable.")
        return
    gender = get_text("Enter Gender : ")
    if gender is None:
        return
    mobile = get_mobile("Enter Mobile Number : ")
    if mobile is None:
        return
    address = input("Enter Address : ")

    customers[customer_id] = {
        "name": name,
        "age": age,
        "gender": gender,
        "mobile": mobile,
        "address": address
    }

    print("\nCustomer Registered Successfully.")
    print("Customer ID :", customer_id)

    customer_id += 1


# SEARCH CUSTOMER
def search_customer():
    print("\nSEARCH CUSTOMER","\n")

    customer_id = get_integer("Enter Customer ID : ")
    if customer_id is None:
        return
    if customer_id in customers:
        print("\nCustomer Found","\n")
        print("Customer ID :", customer_id)
        print("Name        :", customers[customer_id]["name"].upper())
        print("Age         :", customers[customer_id]["age"],"+")
        print("Gender      :", customers[customer_id]["gender"].upper())
        print("Mobile      : +91", customers[customer_id]["mobile"])
        print("Address     :", customers[customer_id]["address"].upper())
    else:
        print("Customer Not Found.")


# UPDATE CUSTOMER
def update_customer():
    print("\nUPDATE CUSTOMER","\n")

    customer_id = get_integer("Enter Customer ID : ")
    if customer_id is None:
        return
    if customer_id in customers:
        print("Enter New Details")
        
        name = get_text("Enter Customer Name : ")
        if name is None:
            return
        age = get_integer("Enter Age : ")
        if age is None:
            return
        elif age == 0:
            print("Invalid Input. 0 Not Acceptable.")
            return
        gender = get_text("Enter Gender : ")
        if gender is None:
            return
        mobile = get_mobile("Enter Mobile Number : ")
        if mobile is None:
            return
        address = input("Enter Address : ")

        customers[customer_id]["name"] = name
        customers[customer_id]["age"] = age
        customers[customer_id]["gender"] = gender
        customers[customer_id]["mobile"] = mobile
        customers[customer_id]["address"] = address
        print("\nCustomer Updated Successfully.")
    else:
        print("Customer Not Found.")


# DELETE CUSTOMER
def delete_customer():
    print("\nDELETE CUSTOMER","\n")

    customer_id = get_integer("Enter Customer ID : ")
    if customer_id is None:
        return
    if customer_id in customers:
        del customers[customer_id]
        print("Customer Deleted Successfully.")
    else:
        print("Customer Not Found.")


# CUSTOMER MENU
def customer_menu_dashboard():
    while True:
        print("\nCUSTOMER MANAGEMENT","\n")

        print("1 Register Customer.")
        print("2 Search Customer.")
        print("3 Update Customer.")
        print("4 Delete Customer.")
        print("0 Back.")

        choice = input("Enter Choice : ")
        if choice == "1":
            register_customer()
        elif choice == "2":
            search_customer()
        elif choice == "3":
            update_customer()
        elif choice == "4":
            delete_customer()
        elif choice == "0":
            break
        else:
            print("Invalid Choice.")



# MODULE 4 : ROOM MANAGEMENT

# Room Dictionary
rooms = {
    101: {"type": "Single", "price": 1000, "status": "Available"},
    102: {"type": "Single", "price": 1000, "status": "Available"},
    201: {"type": "Double", "price": 2500, "status": "Available"},
    202: {"type": "Double", "price": 2500, "status": "Available"},
    301: {"type": "Deluxe", "price": 4000, "status": "Available"},
    302: {"type": "Deluxe", "price": 4000, "status": "Available"}
}


# Booking Dictionary
bookings = {}

# DISPLAY ROOMS
def display_rooms():
    print("\nROOM DETAILS","\n")

    print("ROOM\t TYPE\t\tPRICE(₹)\t STATUS")
    for room_number, details in rooms.items():
        print(room_number,
              "\t",
              details["type"],
              "\t",
              details["price"],
              "\t\t",
              details["status"])


# CHECK ROOM AVAILABILITY
def check_room_availability():
    room_type = get_text("Enter Room Type (Single/Double/Deluxe): ")
    if room_type is None:
        return

    found = False
    for room_number, details in rooms.items():
        if details["type"].lower() == room_type.lower():
            if details["status"] == "Available":
                print("Room", room_number, "is Available.")
                found = True
    if found == False:
        print("No Available Room Found.")


# ALLOCATE ROOM
def allocate_room():
    customer_id = get_integer("Enter Customer ID : ")
    if customer_id is None:
        return
    if customer_id not in customers:
        print("Customer Not Found.")
        return

    room_number = get_integer("Enter Room Number : ")
    if room_number is None:
        return
    if room_number not in rooms:
        print("Invalid Room Number.")
        return

    if rooms[room_number]["status"] != "Available":
        print("Room is Not Available.")
        return

    days = get_integer("Enter Number of Days : ")
    if days is None:
        return
    elif days == 0:
        print("Invalid Input. 0 Not Acceptable.")
        return

    booking_date = input("Enter Booking Date : ")
    checkin_date = input("Enter Check In Date : ")

    booking_id = str(customer_id) + str(room_number)

    bookings[booking_id] = {
        "customer_id": customer_id,
        "room_number": room_number,
        "booking_date": booking_date,
        "checkin_date": checkin_date,
        "days": days
    }

    rooms[room_number]["status"] = "Booked"
    print("\nRoom Allocated Successfully.")
    print("Booking ID :", booking_id)


# SEARCH BOOKING
def search_booking():
    booking_id = input("Enter Booking ID : ")
    if booking_id in bookings:
        print("\nBOOKING DETAILS","\n")

        print("Booking ID    :", booking_id)
        print("Customer ID   :", bookings[booking_id]["customer_id"])
        print("Customer Name :", customers[bookings[booking_id]["customer_id"]]["name"].upper())
        print("Mobile Number : +91", customers[bookings[booking_id]["customer_id"]]["mobile"])
        print("Room Number   :", bookings[booking_id]["room_number"])
        print("Room Type     :", rooms[bookings[booking_id]["room_number"]]["type"].upper())
        print("Booking Date  :", bookings[booking_id]["booking_date"])
        print("Check In Date :", bookings[booking_id]["checkin_date"])
        print("Booking Days  :", bookings[booking_id]["days"])
    else:
        print("Booking Not Found.")


# CANCEL BOOKING
def cancel_booking():
    booking_id = input("Enter Booking ID : ")
    if booking_id in bookings:
        room_number = bookings[booking_id]["room_number"]
        rooms[room_number]["status"] = "Available"
        del bookings[booking_id]
        print("Booking Cancelled Successfully.")
    else:
        print("Booking Not Found.")


# CHECK IN
def check_in():
    booking_id = input("Enter Booking ID : ")
    if booking_id not in bookings:
        print("Booking Not Found.")
    else:
        room_number = bookings[booking_id]["room_number"]
        if rooms[room_number]["status"] == "Booked":
            rooms[room_number]["status"] = "Occupied"
            print("Guest Checked In Successfully.")
        elif rooms[room_number]["status"] == "Occupied":
            print("Guest Already Checked In.")
        else:
            print("Room is not available for Check In.")


# CHECK OUT
def check_out():
    booking_id = input("Enter Booking ID : ")
    if booking_id in bookings:
        room_number = bookings[booking_id]["room_number"]

        if rooms[room_number]["status"] != "Occupied":
            print("Guest Not Checked In.")
            return

        if booking_id not in payments:
            print("Invoice Not Generated Till Now.")
            return

        if payments[booking_id]["status"] != "Paid":
            print("Payment Not Done.")
            return

        rooms[room_number]["status"] = "Checked Out"
        print("Guest Checked Out Successfully.")
    else:
        print("Booking Not Found.")


# ROOM MANAGEMENT MENU
def room_menu_dashboard():
    while True:
        print("\nROOM MANAGEMENT","\n")

        print("1 Display Rooms.")
        print("2 Check Availability.")
        print("3 Allocate Room.")
        print("4 Search Booking.")
        print("5 Cancel Booking.")
        print("6 Check In.")
        print("7 Check Out.")
        print("0 Back.")

        choice = input("Enter Choice : ")
        if choice == "1":
            display_rooms()
        elif choice == "2":
            check_room_availability()
        elif choice == "3":
            allocate_room()
        elif choice == "4":
            search_booking()
        elif choice == "5":
            cancel_booking()
        elif choice == "6":
            check_in()
        elif choice == "7":
            check_out()
        elif choice == "0":
            break
        else:
            print("Invalid Choice.")



# MODULE 5 : FOOD MANAGEMENT

# Food Menu DICTIONARY
food_menu = {
    1: {"name": "Tea          ", "price": 30},
    2: {"name": "Coffee       ", "price": 60},
    3: {"name": "Veg Sandwich ", "price": 110},
    4: {"name": "Veg Thali    ", "price": 180},
    5: {"name": "Veg Biryani  ", "price": 310},
    6: {"name": "Butter Paneer", "price": 290},
    7: {"name": "Masala Kulcha", "price": 80},
    8: {"name": "Mineral Water", "price": 50},
    9: {"name": "Cold Drink   ", "price": 60}
}


# Food Orders DICTIONARY
food_orders = {}

# DISPLAY MENU
def display_menu():
    print("\nFOOD MENU","\n")

    print("CODE\tITEMS\t\t\tPRICE(₹)")
    for food_code, details in food_menu.items():
        print(food_code,
              "\t",
              details["name"],
              "\t\t",
              details["price"])


# PLACE FOOD ORDER
def place_food_order():
    booking_id = input("Enter Booking ID : ")
    if booking_id in bookings:
        room_number = bookings[booking_id]["room_number"]
        if rooms[room_number]["status"] == "Occupied":
            current_order = []
            display_menu()

            while True:
                food_code = get_integer("\nEnter Food Code : ")
                if food_code is None:
                    return
                if food_code not in food_menu:
                    print("Invalid Food Code.")
                    continue

                quantity = get_integer("Enter Quantity : ")
                if quantity is None:
                    return
                elif quantity == 0:
                    print("Invalid Input. 0 Not Acceptable.")
                    return

                found = False
                for item in current_order:
                    if item["food_code"] == food_code:
                        item["quantity"] = quantity
                        found = True
                        break

                if found == False:
                    current_order.append({
                        "food_code": food_code,
                        "item": food_menu[food_code]["name"],
                        "price": food_menu[food_code]["price"],
                        "quantity": quantity
                    })

                choice = input("Add More Items? (Y/N) : ").upper()
                if choice == "Y":
                    continue
                if choice == "N":
                    break
                else:
                    print("Invalid Choice.")
                    break

            while True:
                print("\nCURRENT ORDER","\n")
                for item in current_order:
                    print(item["item"],
                          "\t\t",
                          "Qty :",item["quantity"])

                print("\n1 Confirm Order.")
                print("2 Add New Item.")
                print("3 Remove Item.")
                print("4 Cancel Order.")

                choice = input("Enter Choice : ")
                if choice == "1":
                    if booking_id not in food_orders:
                        food_orders[booking_id] = []
                    food_orders[booking_id].append({
                        "order": current_order,
                        "status": "Preparing"
                    })

                    print("\nFINAL ORDER","\n")
                    for item in current_order:
                        print(item["item"],
                              "\t\t",
                              "Qty :",item["quantity"])

                    print("\nFood Order Placed Successfully.")
                    break
                elif choice == "2":
                    add_new_item(current_order)
                elif choice == "3":
                    remove_item(current_order)
                elif choice == "4":
                    print("Order Cancelled.")
                    break
                else:
                    print("Invalid Choice.")
        else:
            print("Food Order Allowed Only For Occupied Rooms.")
    else:
        print("Booking Not Found.")


# ADD NEW ITEM
def add_new_item(current_order):
    display_menu()

    while True:
        food_code = get_integer("\nEnter Food Code : ")
        if food_code is None:
            break
        if food_code not in food_menu:
            print("Invalid Food Code.")
            continue

        quantity = get_integer("Enter Quantity : ")
        if quantity is None:
            break
        elif quantity == 0:
            print("Invalid Input. 0 Not Acceptable.")
            break

        found = False
        for item in current_order:
            if item["food_code"] == food_code:
                item["quantity"] = quantity
                found = True
                break

        if found == False:
            current_order.append({
                "food_code": food_code,
                "item": food_menu[food_code]["name"],
                "price": food_menu[food_code]["price"],
                "quantity": quantity
            })

        choice = input("Add More Items? (Y/N) : ").upper()
        if choice == "Y":
            continue
        if choice == "N":
            break
        else:
            print("Invalid Choice.")
            break


# REMOVE ITEM
def remove_item(current_order):
    while True:
        print("\nCURRENT ORDER","\n")
        for item in current_order:
            print(item["food_code"],
                  "\t",
                  item["item"],
                  "\t\t",
                  "Qty :",item["quantity"])

        food_code = get_integer("\nEnter Food Code to Remove (0 to Back) : ")
        if food_code is None:
            return
        if food_code == 0:
            break

        found = False
        for item in current_order:
            if item["food_code"] == food_code:
                current_order.remove(item)
                found = True
                print("Food Item Removed Successfully.")
                break

        if found == False:
            print("Food Item Not Found.")
        if len(current_order) == 0:
            print("No Items Left in Current Order.")
            break


# UPDATE FOOD STATUS
def update_food_status():
    booking_id = input("Enter Booking ID : ")
    if booking_id in food_orders:
        print("\nORDERS")

        count = 0
        for order in food_orders[booking_id]:
            count += 1
            print("\nOrder", count)
            for item in order["order"]:
                print(item["item"],
                      "\t\t",
                      "Qty :",item["quantity"])
            print("\nStatus :", order["status"])

        order_number = get_integer("\nEnter Order Number : ")
        if order_number is None:
            return
        if order_number < 1 or order_number > len(food_orders[booking_id]):
            print("Invalid Order Number.")
            return

        print("\n1 Preparing.")
        print("2 Ready.")
        print("3 Served.")
        print("4 Cancelled.")

        choice = input("Enter Choice : ")
        if choice == "1":
            status = "Preparing"
        elif choice == "2":
            status = "Ready"
        elif choice == "3":
            status = "Served"
        elif choice == "4":
            status = "Cancelled"
        else:
            print("Invalid Choice.")
            return

        food_orders[booking_id][order_number - 1]["status"] = status

        print("\nFood Status Updated Successfully.")
    else:
        print("No Food Orders Found.")


# VIEW FOOD STATUS
def view_food_status():
    booking_id = input("Enter Booking ID : ")
    if booking_id in food_orders:
        print("\nFOOD STATUS")

        count = 0
        for order in food_orders[booking_id]:
            count += 1
            print("\nOrder", count)
            for item in order["order"]:
                print(item["item"],
                      "\t\t",
                      "Qty :",item["quantity"])

            print("\nStatus :", order["status"])
    else:
        print("No Food Orders Found.")


# FOOD MANAGEMENT MENU
def food_menu_dashboard():
    while True:
        print("\nFOOD MANAGEMENT","\n")

        print("1 Display Food Menu.")
        print("2 Place Food Order.")
        print("3 Update Food Status.")
        print("4 View Food Status.")
        print("0 Back.")

        choice = input("Enter Choice : ")
        if choice == "1":
            display_menu()
        elif choice == "2":
            place_food_order()
        elif choice == "3":
            update_food_status()
        elif choice == "4":
            view_food_status()
        elif choice == "0":
            break
        else:
            print("Invalid Choice.")



# MODULE 6 : HOUSEKEEPING MANAGEMENT

# Housekeeping Tasks
housekeeping_tasks = []

# DISPLAY CHECKED OUT ROOMS
def display_checkedout_rooms():
    print("\nCHECKED OUT ROOMS","\n")

    found = False
    for room_number in rooms:
        if rooms[room_number]["status"] == "Checked Out":
            print("Room Number :", room_number)
            found = True
    if not found:
        print("No checked out rooms found.")


# DAILY CLEANING SCHEDULE
def daily_cleaning_schedule():
    print("\nDAILY CLEANING SCHEDULE","\n")

    if len(housekeeping_tasks) == 0:
        print("No Cleaning Tasks Available.")
        return

    for task in housekeeping_tasks:
        print("Room Number :",task["room_number"])
        print("Staff  :",task["staff"].upper())
        print("Status :",task["status"].upper())


# CLEANING AFTER CHECKOUT
def cleaning_after_checkout():
    room_number = get_integer("Enter Room Number : ")
    if room_number is None:
        return

    if room_number not in rooms:
        print("Invalid Room Number.")
    elif rooms[room_number]["status"] == "Checked Out":
        housekeeping_tasks.append({
            "room_number": room_number,
            "staff": "Not Assigned",
            "status": "Pending"
        })

        rooms[room_number]["status"] = "Cleaning"
        print("\nCleaning Task Assigned Successfully.")
    elif rooms[room_number]["status"] == "Occupied":
        print("\nGuest is still occupying this room.")
    elif rooms[room_number]["status"] == "Cleaning":
        print("\nCleaning Task Already Assigned.")
    else:
        print("\nNo need to clean this room.")


# ASSIGN HOUSEKEEPING STAFF
def assign_housekeeping_staff():
    room_number = get_integer("Enter Room Number : ")
    if room_number is None:
        return

    found = False
    for task in housekeeping_tasks:
        if task["room_number"] == room_number:
            name = get_text("Enter Staff Name : ")
            if name is None:
                return
            task["staff"] = name
            print("\nStaff Assigned Successfully.")
            found = True
            break

    if found == False:
        print("\nCleaning Task Not Found.")


# UPDATE CLEANING STATUS
def update_cleaning_status():
    room_number = get_integer("Enter Room Number : ")
    if room_number is None:
        return

    found = False
    for task in housekeeping_tasks:
        if task["room_number"] == room_number:
            print("\n1 Pending.")
            print("2 In Progress.")
            print("3 Completed.")

            choice = input("Enter Choice : ")
            if choice == "1":
                task["status"] = "PENDING"
            elif choice == "2":
                task["status"] = "IN PROGRESS"
            elif choice == "3":
                task["status"] = "COMPLETED"
                rooms[room_number]["status"] = "Available"
            else:
                print("Invalid Choice.")
                return
            print("\nCleaning Status Updated Successfully.")
            found = True
            break

    if found == False:
        print("Cleaning Task Not Found.")


# HOUSEKEEPING MENU
def housekeeping_menu_dashboard():
    while True:
        print("\nHOUSEKEEPING MENU","\n")

        print("1 Display Checked Out Rooms.")
        print("2 Daily Cleaning Schedule.")
        print("3 Cleaning After Checkout.")
        print("4 Assign Housekeeping Staff.")
        print("5 Update Cleaning Status.")
        print("0 Back.")

        choice = input("Enter Choice : ")
        if choice == "1":
            display_checkedout_rooms()
        elif choice == "2":
            daily_cleaning_schedule()
        elif choice == "3":
            cleaning_after_checkout()
        elif choice == "4":
            assign_housekeeping_staff()
        elif choice == "5":
            update_cleaning_status()
        elif choice == "0":
            break
        else:
            print("Invalid Choice.")



# MODULE 7 : EMPLOYEE MANAGEMENT

# Employee Dictionary
employees = {}

# Starting Employee ID
employee_id = 1001

# ADD EMPLOYEE
def add_employee():
    global employee_id

    print("\nADD EMPLOYEE","\n")

    name = get_text("Enter Employee Name : ")
    if name is None:
        return
    department = get_text("Enter Department : ")
    if department is None:
        return
    designation = get_text("Enter Designation : ")
    if designation is None:
        return
    mobile = get_mobile("Enter Mobile Number : ")
    if mobile is None:
        return
    shift = get_text("Enter Shift (Morning/Night) : ")
    if shift is None:
        return

    employees[employee_id] = {
        "name": name,
        "department": department,
        "designation": designation,
        "mobile": mobile,
        "shift": shift
    }

    print("\nEmployee Added Successfully.")
    print("Employee ID :", employee_id)

    employee_id += 1


# SEARCH EMPLOYEE
def search_employee():
    print("\nSEARCH EMPLOYEE","\n")

    employee_id = get_integer("Enter Employee ID : ")
    if employee_id is None:
        return
    if employee_id in employees:
        print("\nEmployee Found","\n")
        print("Employee ID :", employee_id)
        print("Name        :", employees[employee_id]["name"].upper())
        print("Department  :", employees[employee_id]["department"].upper())
        print("Designation :", employees[employee_id]["designation"].upper())
        print("Mobile      : +91", employees[employee_id]["mobile"])
        print("Shift       :", employees[employee_id]["shift"].upper())
    else:
        print("Employee Not Found.")


# UPDATE EMPLOYEE
def update_employee():
    print("\nUPDATE EMPLOYEE","\n")

    employee_id = get_integer("Enter Employee ID : ")
    if employee_id is None:
        return
    if employee_id in employees:
        print("Enter New Details","\n")

        name = get_text("Enter Employee Name : ")
        if name is None:
            return
        department = get_text("Enter Department : ")
        if department is None:
            return
        designation = get_text("Enter Designation : ")
        if designation is None:
            return
        mobile = get_mobile("Enter Mobile Number : ")
        if mobile is None:
            return
        shift = get_text("Enter Shift (Morning/Night) : ")
        if shift is None:
            return

        employees[employee_id]["name"] = name
        employees[employee_id]["department"] = department
        employees[employee_id]["designation"] = designation
        employees[employee_id]["mobile"] = mobile
        employees[employee_id]["shift"] = shift
        print("\nEmployee Updated Successfully.")
    else:
        print("Employee Not Found.")


# DELETE EMPLOYEE
def delete_employee():
    print("\nDELETE EMPLOYEE","\n")

    employee_id = get_integer("Enter Employee ID : ")
    if employee_id is None:
        return
    if employee_id in employees:
        del employees[employee_id]
        print("Employee Deleted Successfully.")
    else:
        print("Employee Not Found.")


# EMPLOYEE MANAGEMENT MENU
def employee_menu_dashboard():
    while True:
        print("\nEMPLOYEE MANAGEMENT","\n")

        print("1 Add Employee.")
        print("2 Search Employee.")
        print("3 Update Employee.")
        print("4 Delete Employee.")
        print("0 Back.")

        choice = input("Enter Choice : ")
        if choice == "1":
            add_employee()
        elif choice == "2":
            search_employee()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "0":
            break
        else:
            print("Invalid Choice.")



# MODULE 8 : BILLING MANAGEMENT

# Payment Dictionary
payments = {}

# CALCULATE ROOM BILL
def calculate_room_bill(booking_id):
    room_number = bookings[booking_id]["room_number"]
    room_price = rooms[room_number]["price"]
    days = bookings[booking_id]["days"]
    room_bill = room_price * days
    return room_bill


# CALCULATE ROOM GST
def calculate_room_gst(booking_id):
    room_number = bookings[booking_id]["room_number"]
    room_price = rooms[room_number]["price"]
    room_bill = room_price * bookings[booking_id]["days"]

    if room_price <= 1000:
        gst_rate = 0
    elif room_price <= 7499:
        gst_rate = 5
    else:
        gst_rate = 15

    gst_amount = room_bill * gst_rate / 100
    return gst_rate, gst_amount


# ROOM BILL
def room_bill():
    booking_id = input("Enter Booking ID : ")

    if booking_id in bookings:
        room_bill = calculate_room_bill(booking_id)
        room_gst_rate, room_gst = calculate_room_gst(booking_id)

        print("\nROOM BILL","\n")
        print("Booking ID :", booking_id,"\n")
        print("Total Room Bill        : ₹", room_bill)
        print("Room GST               :", room_gst_rate, "%")
        print("Room GST Amount        : ₹", room_gst)
        print("Total Room Bill Amount : ₹", room_bill + room_gst)
    else:
        print("Booking Not Found.")


# CALCULATE FOOD BILL
def calculate_food_bill(booking_id):

    total = 0
    if booking_id in food_orders:
        for order in food_orders[booking_id]:
            if order["status"] == "Served":
                for item in order["order"]:
                    total += item["price"] * item["quantity"]
    return total


# CALCULATE FOOD GST
def calculate_food_gst(food_bill):
    gst_rate = 5
    gst_amount = food_bill * gst_rate / 100
    return gst_rate, gst_amount


# FOOD BILL
def food_bill():
    booking_id = input("Enter Booking ID : ")

    if booking_id in bookings:
        print("\nFOOD BILL","\n")
        print("Booking ID :", booking_id,"\n")

        if booking_id in food_orders:
            for order in food_orders[booking_id]:
                if order["status"] == "Served":
                    print("ITEMS\t\tQTY\tPRICE(₹)\tAMOUNT(₹)")
                    for item in order["order"]:
                        amount = item["price"] * item["quantity"]
                        print(item["item"],
                              "\t",
                              item["quantity"],
                              "\t",
                              item["price"],
                              "\t\t",
                              amount)

        total = calculate_food_bill(booking_id)
        gst_rate, gst_amount = calculate_food_gst(total)

        print("\nTotal Food Bill        : ₹",total)
        print("Food GST               :",gst_rate, "%")
        print("Food GST Amount        : ₹",gst_amount)
        print("Total Food Bill Amount : ₹",total + gst_amount)
    else:
        print("Booking Not Found.")


# GENERATE INVOICE
def generate_invoice():
    booking_id = input("Enter Booking ID : ")

    if booking_id in bookings:
        customer_id = bookings[booking_id]["customer_id"]
        customer = customers[customer_id]

        room_number = bookings[booking_id]["room_number"]
        room_price = rooms[room_number]["price"]
        room_type = rooms[room_number]["type"]
        days = bookings[booking_id]["days"]

        room_bill = calculate_room_bill(booking_id)
        room_gst_rate, room_gst = calculate_room_gst(booking_id)
        total_room_bill = room_bill + room_gst

        food_bill = calculate_food_bill(booking_id)
        food_gst_rate, food_gst = calculate_food_gst(food_bill)
        total_food_bill = food_bill + food_gst

        final_bill = total_room_bill + total_food_bill

        if booking_id not in payments:
            payments[booking_id] = {"status": "Pending"}

        print("\nHOTEL INVOICE","\n")

        print("Booking ID      :", booking_id)
        print("Customer ID     :", customer_id)
        print("Customer Name   :", customer["name"].upper())
        print("Booking Date    :", bookings[booking_id]["booking_date"])
        print("Check In Date   :", bookings[booking_id]["checkin_date"])
        print("Room Number     :", room_number)
        print("Room Type       :", room_type.upper())
        print("Staying Days    :", days)

        print("\nROOM BILL DETAILS","\n")
        print("Room Price             : ₹", room_price)
        print("Total Room Bill        : ₹", room_bill)
        print("Room GST               :", room_gst_rate, "%")
        print("Room GST Amount        : ₹", room_gst)
        print("Total Room Bill Amount : ₹", total_room_bill)

        print("\nFOOD BILL DETAILS","\n")
        print("Total Food Bill        : ₹", food_bill)
        print("Food GST               :", food_gst_rate, "%")
        print("Food GST Amount        : ₹", food_gst)
        print("Total Food Bill Amount : ₹", total_food_bill)

        print("\nFINAL BILL")
        print("Final Bill Amount      : ₹", final_bill)

    else:
        print("Booking Not Found.")


# PAYMENT STATUS
def payment_status():
    booking_id = input("Enter Booking ID : ")

    if booking_id in bookings:
        if booking_id in payments:
            if payments[booking_id]["status"] == "Paid":
                print("Payment Successful.")
            else:
                print("Payment Not Done.")
                choice = input("Do You Want To Pay The Bill Now? (Y/N) : ").upper()
                if choice == "Y":
                    payments[booking_id]["status"] = "Paid"
                    print("Payment Successful.")
                elif choice == "N":
                    print("Payment Cancelled.")
                else:
                    print("Invalid Choice.")
        else:
            print("Invoice Not Generated Till Now.")
    else:
        print("Booking Not Found.")


# BILLING MENU
def billing_menu_dashboard():
    while True:
        print("\nBILLING MENU","\n")

        print("1 Room Bill.")
        print("2 Food Bill.")
        print("3 Generate Invoice.")
        print("4 Payment Status.")
        print("0 Back.")

        choice = input("Enter Choice : ")
        if choice == "1":
            room_bill()
        elif choice == "2":
            food_bill()
        elif choice == "3":
            generate_invoice()
        elif choice == "4":
            payment_status()
        elif choice == "0":
            break
        else:
            print("Invalid Choice.")



# MODULE 9 : REPORTS

# ROOM REPORT
def room_report():
    print("\nROOM REPORT","\n")

    available = 0
    booked = 0
    occupied = 0
    checkedout = 0
    cleaning = 0

    for room_number, details in rooms.items():
        if details["status"] == "Available":
            available += 1
        elif details["status"] == "Booked":
            booked += 1
        elif details["status"] == "Occupied":
            occupied += 1
        elif details["status"] == "Checked Out":
            checkedout += 1
        elif details["status"] == "Cleaning":
            cleaning += 1

    print("Total Rooms         :", len(rooms))
    print("Available Rooms     :", available)
    print("Booked Rooms        :", booked)
    print("Occupied Rooms      :", occupied)
    print("Checked Out Rooms   :", checkedout)
    print("Cleaning Rooms      :", cleaning)


# EMPLOYEE REPORT
def employee_report():
    print("\nEMPLOYEE REPORT","\n")

    if len(employees) == 0:
        print("No Employee Records Found.")
        return

    for employee_id, details in employees.items():
        print(employee_id,
              "\t",
              details["name"].upper(),
              "\t",
              details["department"].upper(),
              "\t",
              details["shift"].upper())

    print("\nTotal Employees :", len(employees))


# REVENUE REPORT
def revenue_report():
    print("\nREVENUE REPORT","\n")

    total_revenue = 0
    if len(payments) == 0:
        print("No Revenue Found.")
        return

    for booking_id in payments:
        if payments[booking_id]["status"] != "Paid":
            continue

        room_bill = calculate_room_bill(booking_id)
        food_bill = calculate_food_bill(booking_id)
        room_gst_rate, room_gst = calculate_room_gst(booking_id)
        food_gst_rate, food_gst = calculate_food_gst(food_bill)

        total = room_bill + room_gst + food_bill + food_gst

        total_revenue += total
    print("Current Revenue : ₹", total_revenue)


# HOUSEKEEPING REPORT
def housekeeping_report():
    print("\nHOUSEKEEPING REPORT","\n")

    if len(housekeeping_tasks) == 0:
        print("No Housekeeping Tasks.")
        return

    for task in housekeeping_tasks:
        print("Room Number :", task["room_number"])
        print("Staff       :", task["staff"].upper())
        print("Status      :", task["status"].upper())
    print("\nTotal Tasks :",len(housekeeping_tasks))


# REPORTS MENU
def reports_menu_dashboard():
    while True:
        print("\nREPORTS","\n")

        print("1 Room Report.")
        print("2 Employee Report.")
        print("3 Revenue Report.")
        print("4 Housekeeping Report.")
        print("0 Back.")

        choice = input("Enter Choice : ")
        if choice == "1":
            room_report()
        elif choice == "2":
            employee_report()
        elif choice == "3":
            revenue_report()
        elif choice == "4":
            housekeeping_report()
        elif choice == "0":
            break
        else:
            print("Invalid Choice.")



# MODULE 10 : MAIN

# MAIN
def main():
    role = login()

    if role == "Administrator":
        admin_dashboard()
    elif role == "Reception":
        reception_dashboard()
    elif role == "Kitchen":
        kitchen_dashboard()
    elif role == "Housekeeping":
        housekeeping_dashboard()
    elif role == "Manager":
        manager_dashboard()
    else:
        print("\nAccess Denied.")


# START PROGRAM
def start_program():
    while True:
        print("\nWELCOME TO HOTEL MANAGEMENT SYSTEM","\n")
        print("1 Login.")
        print("0 Exit.")

        choice = input("\nEnter Choice : ")
        if choice == "1":
            main()
        elif choice == "0":
            print("Thank You For Using Hotel Management System.")
            print("Program Exited Successfully.")
            break
        else:
            print("Invalid Choice.")

start_program()

