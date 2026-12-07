"""Estimate the electricity cost of one hosting window."""
import argparse
from decimal import Decimal, InvalidOperation


def amount(text):
    try:
        value = Decimal(text)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("Enter a number")
    if not value.is_finite() or value < 0 or value > 10**9:
        raise argparse.ArgumentTypeError("Enter a finite value from 0 to 1 billion")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name, help_text in [
        ("available", "Total hours, including paid hours"),
        ("played", "Paid hours"),
        ("waiting-w", "Average watts while available without a player"),
        ("playing-w", "Average watts during play"),
        ("baseline-w", "Average watts without hosting"),
        ("kwh-price", "USD per additional kWh"),
        ("payout", "USD per paid hour after platform fees"),
    ]:
        parser.add_argument("--" + name, type=amount, required=True, help=help_text)
    args = parser.parse_args()
    if args.available <= 0 or args.played > args.available:
        parser.error("Use positive available hours and at most that many paid hours.")
    waiting = args.available - args.played
    energy = (waiting * args.waiting_w + args.played * args.playing_w) / 1000
    additional = energy - args.available * args.baseline_w / 1000
    cost = additional * args.kwh_price
    balance = args.payout * args.played - cost
    fixed = args.available * (args.waiting_w - args.baseline_w) * args.kwh_price / 1000
    contribution = args.payout - (args.playing_w - args.waiting_w) * args.kwh_price / 1000
    print(f"Wall energy: {energy:.5f} kWh")
    print(f"Additional energy: {additional:.5f} kWh")
    print(f"Additional electricity cost: USD {cost:.5f}")
    print(f"Payout after additional electricity: USD {balance:.5f}")
    print(f"Per available hour: USD {balance / args.available:.5f}")
    if fixed <= 0:
        if fixed < 0:
            print("At zero paid hours, the baseline comparison already shows a saving.")
        else:
            print("The baseline comparison breaks even at zero paid hours.")
        if contribution < 0:
            print(f"Each hour played reduces the balance by USD {-contribution:.5f}.")
    elif contribution <= 0 or contribution * args.available < fixed:
        print("Electricity cannot be covered in this window.")
    else:
        print(f"Break-even paid hours: {fixed / contribution:.5f}")


if __name__ == "__main__":
    main()
