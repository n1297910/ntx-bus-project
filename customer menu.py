# =========================
# Customer Interface
# =========================
def customer_menu(tickets):
    while True:
        display_tickets(tickets)
        choice = input("\nEnter ticket number to buy or Q to quit: ")

        if choice.lower() == "q":
            break

        try:
            choice = int(choice)
            if 1 <= choice <= len(tickets):
                ticket = tickets[choice - 1]
                print("\nPurchase Confirmed")
                print("------------------")
                print(f"Ticket: {ticket.title}")
                print(f"Price: £{ticket.price / 100:.2f}")
            else:
                print("Invalid ticket number.")
        except ValueError:
            print("Please enter a valid number.")


