import random

ZIEL = 21

def deck_erstellen() -> list[int]:
    deck = list(range(1, 12))
    random.shuffle(deck)
    return deck


def hand_summe(hand: list[int]) -> int:
    return sum(hand)


def zeige_hand(hand: list[int]) -> None:
    print("Karten:", hand)
    print("Summe:", hand_summe(hand))


def spieler_zug(deck, hand):
    while True:
        zeige_hand(hand)
        eingabe = input("Möchtest du eine Karte ziehen? (j/n): ")

        if eingabe.lower() == "j":
            if deck:
                hand.append(deck.pop())
                if hand_summe(hand) > ZIEL:
                    print("Du hast verloren!")
                    return False
            else:
                print("Deck ist leer!")
        else:
            return True


def bot_zug(deck, hand):
    while hand_summe(hand) < 17:
        hand.append(deck.pop())


def gewinner(spieler, bot):
    print("\nErgebnis:")
    print("Spieler:", hand_summe(spieler))
    print("Bot:", hand_summe(bot))

    if hand_summe(spieler) > 21:
        print("Bot gewinnt!")
    elif hand_summe(bot) > 21:
        print("Du gewinnst!")
    elif abs(21 - hand_summe(spieler)) < abs(21 - hand_summe(bot)):
        print("Du gewinnst!")
    elif abs(21 - hand_summe(spieler)) > abs(21 - hand_summe(bot)):
        print("Bot gewinnt!")
    else:
        print("Unentschieden!")


def main():
    deck = deck_erstellen()

    spieler = [deck.pop(), deck.pop()]
    bot = [deck.pop(), deck.pop()]

    if spieler_zug(deck, spieler):
        bot_zug(deck, bot)

    gewinner(spieler, bot)


main()    