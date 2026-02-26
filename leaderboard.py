import time
from game import play_game

def show_leaderboard(league):

    print('\n' + '🏆 PREPARING LEADERBOARD 🏆'.upper())
    for i in range(5):
        print('📣' * i, end='', flush=True)
        time.sleep(0.5)
    print('\n')

    print("\n" + "🏆 FINAL LEADERBOARD 🏆".center(50, "🏮"))
    print(f"{'Rank':<5} {'Manager':<15} {'Player':<15} {'Goals':<5}")
    print("-" * 50)

    sorted_managers = sorted(league.items(), key=lambda item: item[1]['Goals'], reverse=True)

    for rank, (name, stats) in enumerate(sorted_managers, 1):
        if rank == 1:
            medal = '🥇'
        elif rank == 2:
            medal = '🥈'
        elif rank == 3:
            medal = '🥉'
        else:
            medal = '🎖'
        print(f"{medal} {rank:<2} {name:<15} {stats['Player']:<15} {stats['Goals']:<5}")
