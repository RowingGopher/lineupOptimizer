CSCI 4140

Assignment: Coding Problem 1

Name: Dylan Henrikson

Project Name: 8+ Lineup Optimizer

Description: Given a CSV file with athlete data, the algorithm outputs the "ideal" lineup for a single 8+ (coxswains not included).

Method: Using dynamic programming, the algorithm begins at bow and moves to stern, adding every available rower (those who row that side and are not already in the lineup). On the first pass, every star rower in the CSV is added to their own individual lineup. On the second pass, every port available is added to each set of individual lineups. On pass three, every star is then added to each individual lineup as long as they are not already in the bow. At this step, some lineups will be the same (same people; order not considered); if two lineups are the same, the boat scores of each are compared and the larger one stays; the weaker crew is destroyed. This repeats for the remaining seats until only nonrepeating full boats (size 8+) remain.

<img width="1652" height="892" alt="image" src="https://github.com/user-attachments/assets/cc6d035e-6b85-4db2-927c-2f5e7aaf688d" />
Figure 1: Example CSV Input File.

<br> Intake: This algorithm intakes a single CSV file with athletes' names, rowing side, average 2K watts, and a 1-10 rating for bow and stern positions. Figure 1 shows the correct orientation and keywords to use.

Scoring: Each individual rower is scored for each position he can row in the boat (i.e., bow, stern, and engine room). Average 2K watts are used to create a "strength" value (1-10). The person with the most watts in the CSV has the highest value, and everyone else's score depends on a ratio to that. For engine room seats, only the "strength" score is used, but for bow and stern, the score is half that value plus half the value of the respective rating, since these seats are more technical or require specific abilities in addition to raw power.

<img width="150" height="200" alt="image" src="https://github.com/user-attachments/assets/85eacbfd-fd05-41e7-be05-1fa596179259" />
<br> Figure 2: Example Successful Terminal Output

<br> <img width="274" height="68" alt="image" src="https://github.com/user-attachments/assets/8243cb66-b541-4ea3-9f47-8e7e9cbf0ffc" />
<br> Figure 3: Example Error Terminal Output 

<br> Output: As shown in Figure 2, the final output reveals the optimal lineup, showing each person in their respective positions. Figure 3 shows the error message if the given CSV is incompatible; in this case, the number of rowers is incomplete. Currently, only one check/filter is applied, but more can be added; some examples could include checking for or understanding sides if instead of "Port", "P" was used.
