
def shaw_user(name):
    print(f'''
          ==============================
                 hello {name}!!!
          ==============================
                === Blackjack ===
          ''')
    
def shaw_cards_amount(name,list_cards,total):
    print(f"""
          {name} hand: {list_cards} | Total:{total}
          """)
    
def shaw_result(total_player,total_computer,winner):
    print(f'''
        Final score: You {total_player} | Computer {total_computer}  
        {winner} win!!
          ''')