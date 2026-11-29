from cards.cards import generate_Deck_of_cards,cards_dealer
from inputs.user_input import input_str
from display.shaw_menus import shaw_user,shaw_cards_amount,shaw_result
from game.turn import calculate_amount,play_turn,check_winner

def main():
    name = input_str("enter your name")
    shaw_user(name)
    cards = {2:2,3:3,4:4,5:5,6:6,7:7,8:8,9:9,10:10,"J":10,"Q":10,"K":10,"A":11}
    deck = generate_Deck_of_cards(cards)
    player_cards = cards_dealer(deck)
    computer_cards = cards_dealer(deck)
    correct_player = name
    while True:
        if correct_player =="computer":
            print("Computer's turn")
            status = play_turn(computer_cards,correct_player,cards,deck)
            if status[0] == False:
                print("you win!!")
                break
            else:
                total_computer = status[1]
                check_winner(total_player,total_computer)
                break
        else:
            status = play_turn(player_cards,correct_player,cards,deck)
            if status[0] == False:
                print("you loss !!!")
                break
            else:
                total_player = status[1]
                correct_player = "computer"
                continue

if __name__ == "__main__":
    main()