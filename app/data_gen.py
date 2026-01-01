
import csv
import random

def generate_synthetic_data(output="dataset.csv", n=500):
    vendors = ["KFC", "Careem", "Uber", "Daraz.pk", "K-Electric", "Bykea"]
    categories = ["Food", "Transport", "Shopping", "Utilities", "Other"]

    narrations = [
        "KFC Branch Karachi 1200 PKR",
        "CAREEM 250 PKR RIDE KARACHI",
        "UBER TRIP LAHORE 330 PKR",
        "POS DARAZ.PK ORDER 4432 1850 PKR",
        "ELECTRICITY BILL K-ELECTRIC DECEMBER",
        "BYKEA RIDE 180 PKR",
        "ATM CASH WITHDRAWAL HBL",
        "IBFT TRANSFER TO AHMED 5000"
    ]

    with open(output, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["narration", "category"])

        for _ in range(n):
            narr = random.choice(narrations)
            cat = categories[narrations.index(narr) % len(categories)]
            writer.writerow([narr, cat])

    print(f"[+] Synthetic dataset created: {output}")

if __name__ == "__main__":
    generate_synthetic_data()


