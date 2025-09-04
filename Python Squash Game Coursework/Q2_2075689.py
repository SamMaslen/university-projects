import random
import matplotlib.pyplot as plt
from squash import winProbability


abilities = [(90, 10), (70, 30), (60, 40), (50, 50), (40, 60), (30, 70), (10, 90)]


def english_game(ra, rb):
    p = ra / (ra + rb)
    a = "Player A"
    b = "Player B"
    a_score = 0
    b_score = 0
    players = [a, b]
    server = random.choice(players)     # Picks a random player to begin the game as the server.
    winning_score = 9

    while a_score < winning_score and b_score < winning_score:
        r = random.random()
        if r < p and server == a:
            a_score += 1
        elif r < p and server == b:
            server = a

        if r > p and server == b:
            b_score += 1
        elif r > p and server == a:
            server = b

        if a_score == 8 and b_score == 8 and random.random() < 0.5:  # Determines whether the game plays to 9 or 10 points depending on a random number roll between 0-1.
            winning_score = 9
        elif a_score == 8 and b_score == 8 and random.random() >= 0.5:
            winning_score = 10

    return a_score, b_score


# print(english_game(50, 50))


def englishProbability(ra, rb, n):
    a_wins = 0
    for x in range(n):
        a_score = english_game(ra, rb)
        if a_score[0] > a_score[1]:
            a_wins += 1

    a_probability = a_wins / n

    return round(a_probability, 2)


# print(englishProbability(70, 70, 100000))


def abilityPlot():
    english_results = []
    pars_results = []
    for x in abilities:
        ra = x[0]
        rb = x[1]
        english_results.append(englishProbability(ra, rb, 100000))
        pars_results.append(winProbability(ra, rb, 100000))
    plt.plot(["90/10", "70/30", "60/40", "50/50", "40/60", "30/70", "10/90"], english_results, 'rD--', label='English Scoring')
    plt.plot(["90/10", "70/30", "60/40", "50/50", "40/60", "30/70", "10/90"], pars_results, 'bo:', label='PARS')
    plt.title("English & Point-a-Rally Scoring Systems")
    plt.xlabel("Player A/B Abilities")
    plt.ylabel("Probability Player A Wins")
    plt.legend(loc='best')
    plt.show()


print(abilityPlot())