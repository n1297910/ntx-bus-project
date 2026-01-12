# =========================
# Administrator Interface
# =========================
def admin_menu(filename, tickets):
    password = input("Enter admin password: ")

    if password != "admin123":
        print("Access denied.")
        return

    while True:
        print("\nADMIN MENU")
        print("1. View tickets")
        print("2. Update ticket price")
        print("3. Add new ticket")
        print("4. Save and exit")

        choice = input("Choose an option: ")

        if choice == "1":
            display_tickets(tickets)

        elif choice == "2":
            display_tickets(tickets)
            try:
                index = int(input("Select ticket number: ")) - 1
                new_price = int(input("New price (in pence): "))
                tickets[index].price = new_price
                print("Price updated.")
            except (ValueError, IndexError):
                print("Invalid input.")

        elif choice == "3":
            title = input("Ticket title: ")
            description = input("Ticket description: ")
            price = input("Ticket price (in pence): ")
            tickets.append(Ticket(title, description, price))
            print("Ticket added.")

        elif choice == "4":
            save_tickets(filename, tickets)
            print("Changes saved.")
            break

        else:
            print("Invalid option.")


