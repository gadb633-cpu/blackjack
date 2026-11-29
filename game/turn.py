from display.shaw_menus import shaw_cards_amount,shaw_user,shaw_result
from inputs.user_input import input_str

def play_turn(list_cards,correct_player,cards,deck):
    status = True
    while status:
        total = calculate_amount(list_cards,cards)
        shaw_cards_amount(correct_player,list_cards,total)
        if correct_player!="computer":
            if check_range_player(total,list_cards) == False:
                return [False]
            choice = input_str("Draw or stand? [d/s]").lower()
            match choice:
                case "d":
                    draw_card(deck,list_cards)
                    continue
                case "s":
                    return [True,total]
                case _:
                    print("only d or s!!")
        if correct_player == "computer":
            if check_range_computer(total,list_cards) == False:
                return [False]
            elif check_range_computer(total,list_cards) == "draw":
                draw_card(deck,list_cards)
                continue
            else:
                return [True,total]
            
def check_winner(total_player,total_computer):
    if total_player > total_computer:
        shaw_result(total_player,total_computer,"you")  
    elif total_computer > total_player:
        shaw_result(total_player,total_computer,"computer")  
    else:
        print("it's a draw")
                  
def draw_card(deck,list_cards):
    list_cards.append(deck[0])
    print(f"drew: {deck[0]}")
    deck.pop(0)
    
def calculate_amount(list_cards,cards):
    total = 0
    for card in list_cards:
        total +=cards[card]
    if total > 21:
        total = check_ace(total,list_cards)    
    return total

def check_range_player(total,list_cards):
    if total == 21:
        return True
    if total > 21:
        if total > 21:
            return False
    return True  

def check_ace(total,list_cards):
    if "A" in list_cards: 
        total -=10
    return total    
       
def check_range_computer(total,list_cards):
    if total == 21:
        return True
    if total > 21:
        if total > 21:
            return False
    elif total <17:
        return "draw"
    else:
        return True