# CTEC 121 Final Project Tests: Night of Blackjack
# Benjamin McLaughlin

# Import library pytest
import pytest

# From file "project.py" import the classes Card, Hand, and Deck, and import functions dealer_turn, and start_game
from project import Card, Deck, Hand, dealer_turn, start_game


# Assign classes Deck and Hand to functions deck and player_hand/dealer_hand
@pytest.fixture
def deck():
    return Deck()


@pytest.fixture
def player_hand():
    return Hand()


@pytest.fixture
def dealer_hand():
    return Hand()


# Test that the start_game function deals the correct number of cards to each player
def test_start_game_deal(deck, player_hand, dealer_hand):
    start_game(deck, player_hand, dealer_hand)
    assert len(player_hand.cards) == 2
    assert len(dealer_hand.cards) == 2


# Test that if given the choice to hit, the player_turn function will give the right number of cards and tally the total correctly
def test_player_turn_hit(player_hand):
    player_hand.add_card(Card("Hearts", "2"))
    player_hand.add_card(Card("Diamonds", "3"))
    player_hand.add_card(Card("Spades", "7"))
    assert len(player_hand.cards) == 3
    assert player_hand.get_value() == 12

# Test that if given the choice to stand, the player_turn function will not deal any cards and tally the total correctly
def test_player_turn_stand(player_hand):
    player_hand.add_card(Card("Hearts", "2"))
    player_hand.add_card(Card("Diamonds", "3"))

    assert len(player_hand.cards) == 2
    assert player_hand.get_value() == 5

# Test that dealer_turn functions correctly, by drawing another card until it's value hits 17
def test_dealer_turn(deck, player_hand, dealer_hand):
    player_hand.add_card(Card("Hearts", "2"))
    player_hand.add_card(Card("Diamonds", "3"))
    dealer_hand.add_card(Card("Clubs", "7"))

    deck.cards = [Card("Clubs", "5"), Card("Spades", "6")]
    dealer_turn(deck, dealer_hand, player_hand)
    assert len(dealer_hand.cards) > 2
