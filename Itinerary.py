import sys

def parse_customer(line):
    prefs = []
    parts = line.strip().split(", ")
    for p in parts:
        hop, t = p.split()
        hop = int(hop)

        if t.startswith("airborne"):
            transport = "airborne"
        else:
            transport = "by-sea"

        prefs.append((hop, transport))
    return prefs


def customer_satisfied(prefs, itinerary):
    for hop, t in prefs:
        if itinerary[hop] == t:
            return True
    return False


def main():
    data = sys.stdin.read().strip().splitlines()

    H = int(data[0])
    C = int(data[1])

    customers = [parse_customer(line) for line in data[2:2+C]]

    # start with all hops by sea
    itinerary = ["by-sea"] * H

    changed = True

    while changed:
        changed = False

        for prefs in customers:
            if customer_satisfied(prefs, itinerary):
                continue

            # find airborne preference
            air_hop = None
            for hop, t in prefs:
                if t == "airborne":
                    air_hop = hop
                    break

            if air_hop is None:
                print("NO ITINERARY")
                return

            if itinerary[air_hop] == "by-sea":
                itinerary[air_hop] = "airborne"
                changed = True

    # final validation
    for prefs in customers:
        if not customer_satisfied(prefs, itinerary):
            print("NO ITINERARY")
            return

    output = []
    for h in range(H):
        output.append(f"{h} {itinerary[h]}")

    print(", ".join(output))


if __name__ == "__main__":
    main()