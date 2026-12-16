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

for r in rowerScores:
    print(r)




