import random
import time

RANK_NAMES = {11:'J', 12:'Q', 13:'K', 14:'A'}
SUITS = ['♠','♥','♦','♣']

TAUNTS_WIN = [
    "Boom! Take that! 💥",
    "Crushed it!",
    "Too easy.",
    "That card never stood a chance.",
    "Victory tastes sweet!",
]
TAUNTS_LOSE = [
    "Ouch, that hurt.",
    "Curses, foiled again!",
    "I'll get you next time...",
    "Not my best moment.",
    "The cards have betrayed me!",
]
WAR_CRIES = [
    "⚔️  WAR HAS BEEN DECLARED!  ⚔️",
    "🔥 THINGS JUST GOT REAL 🔥",
    "💣 TENSION ESCALATES 💣",
]

def make_deck():
    deck = [(r, s) for r in range(2, 15) for s in SUITS]
    random.shuffle(deck)
    return deck

def card_name(card):
    rank, suit = card
    r = RANK_NAMES.get(rank, str(rank))
    return f"{r}{suit}"

def suspense(text="Dealing", n=3):
    for _ in range(n):
        print(text, end="", flush=True)
        for _ in range(3):
            time.sleep(0.15)
            print(".", end="", flush=True)
        print(" ", end="", flush=True)
    print()

def play_war():
    deck = make_deck()
    half = len(deck)//2
    p1, p2 = deck[:half], deck[half:]

    print("=" * 40)
    print("   ⚔️   WELCOME TO CARD WARS!   ⚔️")
    print("=" * 40)
    print("Player 1 vs Player 2 — fight to the last card!\n")

    round_num = 0
    biggest_war = 0
    p1_streak = 0
    p2_streak = 0

    while p1 and p2:
        round_num += 1
        input(f"\n----- Round {round_num} ----- (Enter to draw)  [P1:{len(p1)} cards | P2:{len(p2)} cards]")

        suspense("Drawing cards")
        pile = []
        c1, c2 = p1.pop(0), p2.pop(0)
        pile += [c1, c2]
        print(f"  Player 1 draws: {card_name(c1)}")
        print(f"  Player 2 draws: {card_name(c2)}")

        war_count = 0
        while True:
            if c1[0] > c2[0]:
                print(f"\n>> Player 1 wins the round! {random.choice(TAUNTS_WIN)}")
                print(f">> Player 2: {random.choice(TAUNTS_LOSE)}")
                p1.extend(pile)
                p1_streak += 1
                p2_streak = 0
                break
            elif c2[0] > c1[0]:
                print(f"\n>> Player 2 wins the round! {random.choice(TAUNTS_WIN)}")
                print(f">> Player 1: {random.choice(TAUNTS_LOSE)}")
                p2.extend(pile)
                p2_streak += 1
                p1_streak = 0
                break
            else:
                war_count += 1
                biggest_war = max(biggest_war, war_count)
                print("\n" + random.choice(WAR_CRIES))
                if len(p1) < 4 or len(p2) < 4:
                    print("Not enough cards for full war — pile discarded, round tied!")
                    p1_streak = p2_streak = 0
                    break
                print("Each player places 3 cards face down and 1 face up...")
                for _ in range(3):
                    if p1: pile.append(p1.pop(0))
                    if p2: pile.append(p2.pop(0))
                c1, c2 = p1.pop(0), p2.pop(0)
                pile += [c1, c2]
                print(f"  Player 1 reveals: {card_name(c1)}")
                print(f"  Player 2 reveals: {card_name(c2)}")

        if p1_streak == 3:
            print("🔥 Player 1 is ON FIRE! (3-win streak)")
        if p2_streak == 3:
            print("🔥 Player 2 is ON FIRE! (3-win streak)")

        print(f"   Pile size won: {len(pile)} cards")

    print("\n" + "=" * 40)
    print("           🏁 GAME OVER 🏁")
    print("=" * 40)
    if len(p1) > len(p2):
        print(f"🏆 PLAYER 1 WINS with {len(p1)} cards! 🏆")
    elif len(p2) > len(p1):
        print(f"🏆 PLAYER 2 WINS with {len(p2)} cards! 🏆")
    else:
        print("🤝 It's a perfect draw!")

    print(f"\nTotal rounds played: {round_num}")
    print(f"Biggest war chain: {biggest_war} escalation(s)")
    print("\nThanks for playing Card Wars!")

if __name__ == "__main__":
    play_war()
    