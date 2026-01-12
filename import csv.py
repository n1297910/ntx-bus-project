import csv

# =========================
# Ticket Class
# =========================
class Ticket:
    def __init__(self, title, description, price):
        self.title = title
        self.description = description
        self.price = int(price)  # stored in pence