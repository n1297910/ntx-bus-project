# =========================
# Save tickets to CSV
# =========================
def save_tickets(filename, tickets):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "topup_title",
            "topup_description",
            "topup_price_in_pence"
        ])
        for t in tickets:
            writer.writerow([t.title, t.description, t.price])


