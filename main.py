seats={1:None,2:None,3:None,4:None,5:None,6:None,7:None,8:None,9:None}
reservations={}
booking_id=53

while True:
    print("\n-- Online reservation system--")
    print("1.view available seats")
    print("2.book a seat")
    print("3. view my reservation")
    print("4.cancel reservation")
    print("0.Exit")

    ch=input("enter ur choice [0-4]:")

    if ch=="1":
        for seat,name in seats.items():
            if name is None:
                print("seat ",seat,":Available")
            else:
                print("seat ",seat,":Booked")
    elif ch=="2":
        name= input("enter ur name: ")
        seat =int(input("enter ur seat: "))

        if seat not in seats:
            print("Invalid seat number")
        elif seats[seat] is not None:
            print("seat already booked")
        else:
            seats[seat]=name
            reservations[booking_id]={"name":name,"seat":seat}

            print("reservation successful!")
            print("Book Id:",booking_id)
            print("name:",name)
            print("seat:",seat)

            booking_id +=1

    elif ch == "3":
        bid =int(input("enter ur booking id: "))

        if bid in reservations:
            print("booking id:", bid)
            print("name:",reservations[bid]["name"])
            print("seat:",reservations[bid]["seat"])
        else:
            print("reservations not found")

    elif ch =="4":
        bid=int(input("enter booking id to cancel: "))
        if bid in reservations:
            seat=reservations[bid]["seat"]
            seats[seat]=None
            del reservations[bid]
            print("reservations cancelled successfully")
        else:
            print("reservation not found")
    elif ch =="0":
        print("thank you")
        break
    else:
        print("Invalid choice")