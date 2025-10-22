NUM_TICKETS_PER_DAY = 10
ODDS_PER_TICKET = 1 / 5.25  # ~0.1905

def expected_prizes(days):
    return round(days * NUM_TICKETS_PER_DAY * ODDS_PER_TICKET, 2)

if __name__ == "__main__":
    print("Days\tExpected Prizes")
    for days in range(1, 28):
        print(f"{days}\t{expected_prizes(days)}")
