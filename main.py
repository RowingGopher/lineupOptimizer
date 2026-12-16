import csv
# Read CSV file
with open("lineup_final.csv") as fp:
    reader = csv.reader(fp, delimiter=",", quotechar='"')
    # next(reader, None)  # skip the headers
    data_read = [row for row in reader]

print(data_read)

# Generates arrays used to describe each rower.
rows = []
for row in data_read[1:]:
    rows.append(row)
print(rows)

names = []
for row in rows:
    names.append(row[0])
sides = []
for row in rows:
    sides.append(row[1])
watts = []
for row in rows:
    watts.append(int(row[2]))
sternRating = []
for row in rows:
    sternRating.append(int(row[3]))
bowRating = []
for row in rows:
    bowRating.append(int(row[4]))
numRowers = len(rows)

numPortRowers = sides.count("Port")
numStarRowers = sides.count("Star")

# Checks if the given roster can even make a boat, if not outputs message and quits.
if numPortRowers < 4 or numStarRowers < 4:
    print("Not enough ports or stars.")
    exit()

# Creates a score for each rower based on the watts of the fastest rower. Fastest rower
# gets 10 points and every one else gets a ratio base upon that.
ergScores = []
maxWatts = max(watts)
for w in watts:
    ergScores.append(w / maxWatts * 10)

# Creates two arrays that describe the configuration of the boat.
boatSides = ["Star", "Port", "Star", "Port", "Star", "Port", "Star", "Port"]
seatTypes = ["Bow", "Bow", "Engine", "Engine", "Engine", "Engine", "Stern", "Stern"]

rowerScores = []

# Gives each rower a score for each position in the boat they could sit in.
for r in range(numRowers):
    tempScores = []
    for s in range(8):
        if sides[r] != boatSides[s]:
            tempScores.append(None)
        elif seatTypes[s] == "Bow":
            tempScores.append(0.5 * ergScores[r] + 0.5 * bowRating[r])
        elif seatTypes[s] == "Stern":
            tempScores.append(0.5 * ergScores[r] + 0.5 * sternRating[r])
        else:
            tempScores.append(ergScores[r])
    rowerScores.append(tempScores)

lineups = [[[], 0]]

# Creates new versions of lineups by adding all available rowers to the seat being
# tested for. If this lineup has never existed before (those people in a boat together
# order not accounted for), then the new lineup is added to the overall lineup array.
# If a combination of those people exist already, the lineups "ideal" score outputs are
# compared and only the higher score is kept.
for seat in range(8):
    newLineups = []

    for lineup in lineups:

        for r in range(numRowers):

            # Checks if a person is already in the lineup.
            if r in lineup[0]:
                continue
            # Checks if the seat being looked at follows the side they row.
            if rowerScores[r][seat] is None:
                continue

            newSeated = lineup[0] + [r]
            newTotal = lineup[1] + rowerScores[r][seat]

            # Checks if a combination of this lineup exists, if it does, only the lineup
            # with the highest score is kept.
            found = False
            for presentRowers in newLineups:
                if sorted(presentRowers[0]) == sorted(newSeated):
                    found = True

                    if newTotal > presentRowers[1]:
                        presentRowers[0] = newSeated
                        presentRowers[1] = newTotal
                    break

            if not found:
                newLineups.append([newSeated, newTotal])

    lineups = newLineups

# Goes through all completed boat lineups selecting the fastest one.
best = lineups[0]
for lineup in lineups:
    if lineup[1] > best[1]:
        best = lineup

bestSeated = best[0]

# Prints the optimal lineup giving the seat and the persons name.
print(f"Optimal lineup:")
print("Seat 8: ", names[bestSeated[7]])
print("Seat 7: ", names[bestSeated[6]])
print("Seat 6: ", names[bestSeated[5]])
print("Seat 5: ", names[bestSeated[4]])
print("Seat 4: ", names[bestSeated[3]])
print("Seat 3: ", names[bestSeated[2]])
print("Seat 2: ", names[bestSeated[1]])
print("Seat 1: ", names[bestSeated[0]])



