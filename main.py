import art
from random import *

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def deal_card():
    return choice(cards)

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
        
    return sum(cards)

def compare_score(player_score, computer_score):
    if computer_score == player_score:
        return "Draw"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack 😱"
    elif player_score == 0:
        return "Win with a Blackjack 😎"
    elif player_score > 21:
        return "You went over. You lose 😭"
    elif computer_score > 21:
        return "Opponent went over. You win 😁"
    elif player_score > computer_score:
        return "You win 😃"
    else:
        return "You lose 😤"

def game():
    start = input("Do you want to play a game of Blackjack? Type \'y\' or \'n\': ")
    is_game_over = False
    computer_score = -1
    player_score = -1

    if start == "y":
        print(art.logo)
        player_cards = [choice(cards), choice(cards)]
        computer_cards = [choice(cards), choice(cards)]

        while not is_game_over:
            computer_score = calculate_score(computer_cards)
            player_score = calculate_score(player_cards)
            print(f"    Your cards: {player_cards}, current score: {player_score}")
            print(f"    Computer's first card: {computer_cards[0]}")

            if computer_score == 0  or player_score == 0 or player_score > 21:
                is_game_over = True
            else:
                get_next_card = input("Type 'y' to get another card, type 'n' to pass: ")
                if get_next_card == "y":
                    player_cards.append(deal_card())
                else:
                    is_game_over = True

        while computer_score != 0 and computer_score < 17:
            computer_cards.append(deal_card())
            computer_score = calculate_score(computer_cards)

        print(f"    Your final hand: {player_cards}, final score: {player_score}")
        print(f"    Computer's final hand: {computer_cards}, final score: {computer_score}")
        print(compare_score(player_score, computer_score))
        game()

game()