from statistics import Statistics

from matchers import And, HasAtLeast, Or, PlaysIn
from player_reader import PlayerReader


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matchers = [
        Or(
            HasAtLeast(45, "goals"),
            HasAtLeast(70, "assists"),
        ),
        And(
            HasAtLeast(70, "points"),
            Or(
                PlaysIn("COL"),
                PlaysIn("FLA"),
                PlaysIn("BOS"),
            ),
        ),
    ]

    for matcher in matchers:
        for player in stats.matches(matcher):
            print(player)
        print()


if __name__ == "__main__":
    main()
