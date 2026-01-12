# =========================
# Load tickets from CSV
# =========================
def load_tickets(filename):
    tickets = []
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tickets.append(
                Ticket(
                    row["topup_title"],
                    row["topup_description"],
                    row["topup_price_in_pence"]
                )
            )
    return tickets


