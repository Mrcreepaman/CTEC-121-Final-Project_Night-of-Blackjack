# CTEC 121 Final Project: Night of Blackjack
# Benjamin McLaughlin

# Import random library
import random

# Create a deck of cards with suits and ranks, assigning a value to each rank
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
values = {"Ace": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "Jack": 10, "Queen": 10, "King": 10}


# Define class Card
class Card:
    # initalize class by storing the suit and rank of each individual card
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    # When called upon returns the suit and rank of a card
    def __str__(self):
        return f"{self.rank} of {self.suit}"


# Define class Deck
class Deck:
    # initialize class by storing all 52 possible cards in a deck as self.cards
    def __init__(self):
        self.cards = [Card(suit, rank) for suit in suits for rank in ranks]

    # Defines method shuffle by taking the random.shuffle function and running the deck of cards through it
    def shuffle(self):
        random.shuffle(self.cards)

    # Defines method deal as returning a number of cards when called upon
    # Said cards are then removed from class memory
    def deal(self):
        return self.cards.pop()


# Defines class Hand
class Hand:
    # Initializes class by creating an empty list of a hand
    def __init__(self):
        self.cards = []

    # Defines method add_card as calling upon a card and then storing it in the empty list
    def add_card(self, card):
        self.cards.append(card)

    # Defines method get_value
    # Call upon the value of each card rank within your hand and add it together, storing that number as "value"
    # If there is an "Ace" within your hand and your total value is below 11, then turn the stored value of an Ace from a 1 to an 11
    def get_value(self):
        value = sum(values[card.rank] for card in self.cards)
        if "Ace" in [card.rank for card in self.cards] and value <= 11:
            value += 10
        return value


# Define custom function start_game
def start_game(deck, player_hand, dealer_hand):
    # Call method shuffle within the deck class
    deck.shuffle()

    # Deal 2 cards to both the player and dealer
    player_hand.add_card(deck.deal())
    dealer_hand.add_card(deck.deal())
    player_hand.add_card(deck.deal())
    dealer_hand.add_card(deck.deal())


# Define custom function player_turn
def player_turn(deck, player_hand):
    # Create a forever loop
    while True:
        # Print out which cards are in the player's hand by looping through each card
        print("Player's Hand:")
        for card in player_hand.cards:
            print(card)
        # Call method get_value from the Hand class in order to print out the value of the player's hand
        print("Total Value:", player_hand.get_value())
        # Print empty line
        print()

        # Ask the player if they want to hit (new card) or stand (no new cards)
        choice = input("Do you want to hit or stand? (h/s): ")
        # Print new line
        print()

        # if the player chose to hit, add another card to their hand
        if choice.lower() == "h":
            player_hand.add_card(deck.deal())

            # If that card would cause the value of their hand to exceed 21, print out their hand and value, tell them they lost, and exit the program
            if player_hand.get_value() > 21:
                print("Player's Hand:")
                for card in player_hand.cards:
                    print(card)
                print("Total Value:", player_hand.get_value())
                print("Busted! You lose.")
                return False
        # If they chose to stand, return true and continue to the dealer's turn
        elif choice.lower() == "s":
            return True


# Define function dealer_turn
def dealer_turn(deck, dealer_hand, player_hand):
    # Make a forever loop that ends if the dealer gets a hand value of 17 or above
    while dealer_hand.get_value() < 17:
        # If the hand value is below 17, add a card till it gets there
        dealer_hand.add_card(deck.deal())

    # Print out dealer's hand and value
    print("Dealer's Hand:")
    for card in dealer_hand.cards:
        print(card)
    print("Total Value:", dealer_hand.get_value())
    print()

    # If the dealer busts (gets a hand value over 21) tell the player they win
    if dealer_hand.get_value() > 21:
        print("Dealer Busted! You win.")
    # If the dealer gets a higher value then you, tell the player the dealer wins
    elif dealer_hand.get_value() > player_hand.get_value():
        print("Dealer wins.")
    # If they beat the dealer, tell them they win
    elif dealer_hand.get_value() < player_hand.get_value():
        print("You win!")
    # If they tie, tell them they tie
    else:
        print("It's a tie!")


# Define main
def main():
    # Print out welcome message and a new line
    print("Welcome to Blackjack!")
    print()

    # Call upon the classes Hand and Deck and assign them to variables
    deck = Deck()
    player_hand = Hand()
    dealer_hand = Hand()

    # Run the start_game function, passing in the deck and each hand as variables
    start_game(deck, player_hand, dealer_hand)

    # If the player_turn function returns True, proceed with the dealer's turn, else the program ends
    if player_turn(deck, player_hand):
        dealer_turn(deck, dealer_hand, player_hand)


# Call main
if __name__ == "__main__":
    main()
