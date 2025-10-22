import matplotlib.pyplot as plt

NUM_TICKETS_PER_DAY = 10
ODDS_PER_TICKET = 1 / 5.25  # ~0.1905

def expected_prizes(days):
    return round(days * NUM_TICKETS_PER_DAY * ODDS_PER_TICKET, 2)

if __name__ == "__main__":
    print("Days\tExpected Prizes")
    for days in range(1, 28):
        print(f"{days}\t{expected_prizes(days)}")


NUM_TICKETS_PER_DAY = 10
ODDS_PER_TICKET = 1 / 5.25  # ~0.1905

def expected_prizes(days):
    return days * NUM_TICKETS_PER_DAY * ODDS_PER_TICKET

days_list = list(range(1, 28))
prizes_list = [expected_prizes(days) for days in days_list]

plt.figure(figsize=(8, 5))
plt.plot(days_list, prizes_list, marker='o', color='blue')
plt.title("Expected Number of Prizes vs Days Played")
plt.xlabel("Days Played")
plt.ylabel("Expected Number of Prizes")
plt.grid(True)
plt.tight_layout()
plt.show()
