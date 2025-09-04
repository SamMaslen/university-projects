import random, csv
import matplotlib.pyplot as plt


def game(ra, rb):
    p = ra / (ra + rb)  # Calculates the probability of player A winning.
    a_score = 0  # The variables used to store the scores.
    b_score = 0
    game_over = False

    while not game_over:
        r = random.random()  # Generates a random number between 0 and 1.
        if r < p:
            a_score += 1  # Increases "a"'s score by 1 if the probability of "a" winning is higher than the random
        else:             # number that was generated, and increases "b"'s score by 1 if it isn't.
            b_score += 1

        if a_score >= 11 and a_score >= b_score + 2:  # The game will end if either score reaches 11 and if the
            game_over = True                          # score is at least 2 points higher than the other.
        elif b_score >= 11 and b_score >= a_score + 2:
            game_over = True

    return a_score, b_score  # Returns the two scores as a tuple.


# print(game(70, 30))


def winProbability(ra, rb, n):
    a_wins = 0

    for x in range(n):
        a_score = game(ra, rb)
        if a_score[0] > a_score[1]:    # Iterates through n games and counts how many wins "a" gets.
            a_wins += 1

    a_probability = a_wins / n  # Calculates the probability of "a" winning, given the number of games played.

    return round(a_probability, 2)


# print(winProbability(70, 30, 100000))


def csvReader():
    with open("abilities.csv") as f:
        reader = csv.reader(f)
        next(reader, None)
        data = [tuple(map(int, row)) for row in reader]
        return data


def abilityPlot():
    results = []
    for x in csvReader():   # Iterates through the items in the tuple generated from function csvReader.
        ra = x[0]
        rb = x[1]
        results.append(winProbability(ra, rb, 100000))
    plt.plot(["60/20", "100/55", "50/40", "20/70", "95/85"], results, 'rD--')   # Plots the results to a graph using matplotlib.
    plt.title("Point-a-Rally Scoring System")
    plt.xlabel("Player A/B Abilities")
    plt.ylabel("Probability Player A Wins")
    plt.show()


print(abilityPlot())


def game2(ra, rb, m):
    a_wins = 0
    b_wins = 0
    while (a_wins < m) & (b_wins < m):
        score = game(ra, rb)
        if max(score[0], score[1]) == score[0]:
            a_wins = a_wins + 1
        else:
            b_wins = b_wins + 1
    return a_wins, b_wins


def winProbability2(ra, rb, m, n):
    a_wins = 0
    b_wins = 0
    for i in range(0, n, 1):
        score = game2(ra, rb, m)
        if max(score[0], score[1]) == score[0]:
            a_wins = a_wins + 1
        else:
            b_wins = b_wins + 1
    return a_wins / (a_wins + b_wins)


def minimumGames(ra, rb):
    wins = 1
    while True:
        if winProbability2(ra, rb, wins, 100000) >= 0.9:
            print("Probability:", (winProbability2(ra, rb, wins, 100000)))
            print("Wins:", wins)
            break
        wins += 1


# print(minimumGames(60, 40))