import time
import random

def play_game():
    
    print('')
    print("SYSTEM STATUS: ", end='', flush=True)
    time.sleep(3)
    print("ONLINE")
    print('')
    time.sleep(2)
    print("🏮🏮 THE APEX DYNASTY V3 🏮🏮".center(50), flush=True)
    time.sleep(1.5)
    print("🏮🏮 The Ultimate Player Leaderboard 🏮🏮".center(50), flush=True)
    print('\nLoading... Hang on...')
    for i in range(9):
        print('🥅' * i, end='')
        time.sleep(1)
    print('\n')

    # Registration
    league = {}
    print('-- NOW AT THE REGISTRATION COUNTER --'.center(50))
    time.sleep(1)
    print('-' * 50)

    while True:
        try:
            total_users = int(input('How many managers will take part? '))
            print('')
            break
        except ValueError:
            print('Please enter a number.')

    for i in range(total_users):
        print(f"📝 Welcome manager {i+1}")
        while True:
            name = input("Enter your name: ").title().strip()
            player = input("Your favourite player: ").title().strip()
            print('')
            allowed_styles = ["Possession Based", "Tiki Taka", "Attacking", "Counter", "Defensive"]

            while True:
                print(f"Choose style: {', '.join(allowed_styles)}")
                style_input = input("Enter your style: ").title().strip()
                if style_input in allowed_styles:
                    style = style_input
                    print('')
                    break
                else:
                    print(f"❌ '{style_input}' is not valid. Choose from the list.")

            if name.replace(' ', '').isalnum() and player.replace(' ', '').isalnum():
                league[name] = {
                    "Player": player,
                    "Goals": 0,
                    "Style": style,
                    "Energy": 100
                }
                break
            else:
                print("Use only letters for name and player. No empty fields.")

    print('Analysing... 🤔')
    time.sleep(2)
    for i, (name, stats) in enumerate(league.items(), 1):
        print(f" {i}. {stats['Player']} will be managed by {name}")
    time.sleep(2)

    # Matchday simulation
    print("\n" + "⚽⚽ MATCHDAY SIMULATOR ⚽⚽".center(50, '-'))
    for name, stats in league.items():
        print(f"\n{name}'s turn! {stats['Player']} is on the pitch.")
        input(f"Press ENTER to shoot for {stats['Player']}...")

        if stats['Energy'] <= 0:
            print(f"😵 {stats['Player']} is out of energy!")
            continue

        # Determine goals based on style
        if stats['Style'] in ['Counter', 'Attacking']:
            time.sleep(1)
            print(f"{stats['Player']} unleashes a powerful strike! 🚀")
            goal = random.randint(0, 5)
            if goal > 0:
                print(f"GOAAAALLL! 💥 {stats['Player']} scores!")
                stats['Goals'] += goal
                stats['Energy'] -= 20
            else:
                print("🧤 What a save!")

        elif stats['Style'] in ['Tiki Taka', 'Possession Based']:
            print(f"Beautiful buildup... {stats['Player']} places a finesse shot.")
            goal = random.randint(0, 2)
            if goal > 0:
                print(f"GOAAAALLL! 🧙 Magical finish!")
                stats['Goals'] += goal
                stats['Energy'] -= 10
            else:
                print("🧤 The keeper denies him!")

        elif stats['Style'] == 'Defensive':
            print(f"{stats['Player']} fires from 45 yards! 🚀")
            goal = random.randint(0, 1)
            if goal > 0:
                print(f"UNBELIEVABLE! GOAAAALLL!")
                stats['Goals'] += goal
                stats['Energy'] -= 25
            else:
                print("🧤 Saved! What a strike though!")

        time.sleep(1)
        print(f"{name}'s {stats['Player']} now has {stats['Goals']} goals.")
        print(f"Energy left: {stats['Energy']}%")
        print('-' * 50)
        time.sleep(1)

    return league
