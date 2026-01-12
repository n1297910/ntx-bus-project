
# =========================
# Main Program
# =========================
def main():
    filename = "mobile_products.csv"
    tickets = load_tickets(filename)

    print("=================================")
    print(" NCTX BUS TICKET SYSTEM ")
    print("=================================")

    while True:
        print("\nMAIN MENU")
        print("1. Customer")
        print("2. Administrator")
        print("Q. Quit")

        choice = input("Select an option: ")

        if choice == "1":
            customer_menu(tickets)

        elif choice == "2":
            admin_menu(filename, tickets)

        elif choice.lower() == "q":
            print("Goodbye!")
            break

        else:
            print("Invalid selection.")


# =========================
# Run Program
# =========================
if __name__ == "__main__":
    main()

