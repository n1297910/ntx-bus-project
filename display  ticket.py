# =========================
# Display tickets
# =========================
def display_tickets(tickets):
    print("\nAvailable Tickets:")
    for i, ticket in enumerate(tickets, start=1):
        print(f"{i}. {ticket.title} - £{ticket.price / 100:.2f}")
