from game import play_game
from leaderboard import show_leaderboard

def main():
    league = play_game()
    show_leaderboard(league)

if __name__ == "__main__":
    main()
