import random

def generate_Deck_of_cards(cards):
    deck = []
    count = 0
    while count !=4:
        for card in cards:
            deck.append(card)
        count +=1
    random.shuffle(deck)
    return deck

def cards_dealer(deck):
    card1 = deck[0]
    deck.pop(0)
    card2 = deck[0]
    deck.pop(0)
    return [card1,card2]