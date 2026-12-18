import json
from math import floor
def parse_line(line):
    parts = line.rstrip("\n").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    name = parts[0].strip()
    km_str = parts[1].strip()
    if not km_str.isdigit():
        raise ValueError("km must be a whole number")
    km = int(km_str)
    if km < 1 or km > 150:
        raise ValueError("km must be from 1 to 150")
    return (name, km)
def points_earned(km):
    return floor(km / 10)
def load_totals(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
assert parse_line("Kamola,35 \n") == ("Kamola", 35)
assert parse_line(" Rustam , 80 ") == ("Rustam", 80)
assert points_earned(35) == 3
assert points_earned(40) == 4
assert points_earned(9) == 0
assert load_totals("no_such_file.json") == {}
totals = load_totals("totals.json")
lines = []
found = True
try:
    with open("today.csv", "r") as f:
        f.readline()
        lines = f.readlines()
except FileNotFoundError:
    print("File today.csv not found")
    found = False
if found:
    accepted = 0
    rejected = 0
    today_km = 0
    errors = []
    for line_num, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            rider, km = parse_line(line)
            totals[rider] = totals.get(rider, 0) + km
            today_km += km
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_num}: {error}")
    with open("errors.txt", "w") as f:
        for err in errors:
            f.write(err + "\n")
    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)
    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_km} km\n")
    print(f"Accepted rides: {accepted}")
    print(f"Rejected rides: {rejected}")
    print(f"Kilometres today: {today_km}")
    print(f"Points earned: {points_earned(today_km)}")
    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_rider = ""
        top_km = -1
        for rider, km in totals.items():
            print(f"  {rider}: {km}")
            if km > top_km:
                top_km = km
                top_rider = rider
        print(f"Top rider: {top_rider} ({top_km} km)")