import tkinter as tk
from tkinter import messagebox, simpledialog
import random


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    def value(self):
        """Return the blackjack value of the card"""
        if self.rank in ['Jack', 'Queen', 'King']:
            return 10
        elif self.rank == 'Ace':
            return 11
        else:
            return int(self.rank)

    def get_display_name(self):
        """Get short display name for GUI"""
        suit_symbols = {'Hearts': '♥', 'Diamonds': '♦', 'Clubs': '♣', 'Spades': '♠'}
        return f"{self.rank}\n{suit_symbols[self.suit]}"


class Deck:
    def __init__(self):
        self.cards = []
        self.build()
        self.shuffle()

    def build(self):
        """Build a standard 52-card deck"""
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        """Shuffle the deck"""
        random.shuffle(self.cards)

    def deal_card(self):
        """Deal one card from the deck"""
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            self.build()
            self.shuffle()
            return self.cards.pop()


class Hand:
    def __init__(self):
        self.cards = []
        self.value = 0
        self.aces = 0

    def add_card(self, card):
        """Add a card to the hand"""
        self.cards.append(card)
        self.value += card.value()

        if card.rank == 'Ace':
            self.aces += 1

        self.adjust_for_ace()

    def adjust_for_ace(self):
        """Adjust hand value if aces are present and value > 21"""
        while self.value > 21 and self.aces > 0:
            self.value -= 10
            self.aces -= 1

    def clear(self):
        """Clear the hand"""
        self.cards = []
        self.value = 0
        self.aces = 0


class BlackjackGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Blackjack Game")
        self.root.geometry("900x700")
        self.root.configure(bg='#0B5345')

        # Game variables
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()
        self.player_chips = 1000
        self.current_bet = 0
        self.game_in_progress = False
        self.dealer_hidden = True

        self.setup_gui()

    def setup_gui(self):
        """Setup the GUI elements"""
        # Title
        title_label = tk.Label(self.root, text="BLACKJACK",
                               font=('Arial', 24, 'bold'),
                               fg='gold', bg='#0B5345')
        title_label.pack(pady=10)

        # Chips and bet info
        self.info_frame = tk.Frame(self.root, bg='#0B5345')
        self.info_frame.pack(pady=10)

        self.chips_label = tk.Label(self.info_frame, text=f"Chips: ${self.player_chips}",
                                    font=('Arial', 14, 'bold'),
                                    fg='white', bg='#0B5345')
        self.chips_label.pack(side=tk.LEFT, padx=20)

        self.bet_label = tk.Label(self.info_frame, text=f"Current Bet: ${self.current_bet}",
                                  font=('Arial', 14, 'bold'),
                                  fg='white', bg='#0B5345')
        self.bet_label.pack(side=tk.LEFT, padx=20)

        # Dealer section
        dealer_frame = tk.Frame(self.root, bg='#0B5345')
        dealer_frame.pack(pady=20)

        tk.Label(dealer_frame, text="DEALER",
                 font=('Arial', 16, 'bold'),
                 fg='white', bg='#0B5345').pack()

        self.dealer_value_label = tk.Label(dealer_frame, text="",
                                           font=('Arial', 12),
                                           fg='white', bg='#0B5345')
        self.dealer_value_label.pack()

        self.dealer_cards_frame = tk.Frame(dealer_frame, bg='#0B5345')
        self.dealer_cards_frame.pack(pady=10)

        # Player section
        player_frame = tk.Frame(self.root, bg='#0B5345')
        player_frame.pack(pady=20)

        tk.Label(player_frame, text="PLAYER",
                 font=('Arial', 16, 'bold'),
                 fg='white', bg='#0B5345').pack()

        self.player_value_label = tk.Label(player_frame, text="",
                                           font=('Arial', 12),
                                           fg='white', bg='#0B5345')
        self.player_value_label.pack()

        self.player_cards_frame = tk.Frame(player_frame, bg='#0B5345')
        self.player_cards_frame.pack(pady=10)

        # Game controls
        self.controls_frame = tk.Frame(self.root, bg='#0B5345')
        self.controls_frame.pack(pady=20)

        # Betting controls
        self.bet_frame = tk.Frame(self.controls_frame, bg='#0B5345')
        self.bet_frame.pack(pady=10)

        tk.Label(self.bet_frame, text="Place Bet:",
                 font=('Arial', 12),
                 fg='white', bg='#0B5345').pack(side=tk.LEFT)

        self.bet_entry = tk.Entry(self.bet_frame, width=10, font=('Arial', 12))
        self.bet_entry.pack(side=tk.LEFT, padx=10)

        self.deal_button = tk.Button(self.bet_frame, text="Deal",
                                     command=self.deal_cards,
                                     font=('Arial', 12, 'bold'),
                                     bg='#28B463', fg='white',
                                     width=8)
        self.deal_button.pack(side=tk.LEFT, padx=10)

        # Game action buttons
        self.action_frame = tk.Frame(self.controls_frame, bg='#0B5345')
        self.action_frame.pack(pady=10)

        self.hit_button = tk.Button(self.action_frame, text="Hit",
                                    command=self.hit,
                                    font=('Arial', 12, 'bold'),
                                    bg='#E74C3C', fg='white',
                                    width=8, state=tk.DISABLED)
        self.hit_button.pack(side=tk.LEFT, padx=10)

        self.stand_button = tk.Button(self.action_frame, text="Stand",
                                      command=self.stand,
                                      font=('Arial', 12, 'bold'),
                                      bg='#F39C12', fg='white',
                                      width=8, state=tk.DISABLED)
        self.stand_button.pack(side=tk.LEFT, padx=10)

        # Message area
        self.message_label = tk.Label(self.root, text="Place your bet and click Deal to start!",
                                      font=('Arial', 14, 'bold'),
                                      fg='yellow', bg='#0B5345')
        self.message_label.pack(pady=20)

        # New game button
        self.new_game_button = tk.Button(self.root, text="New Game",
                                         command=self.new_game,
                                         font=('Arial', 12, 'bold'),
                                         bg='#8E44AD', fg='white',
                                         width=12)
        self.new_game_button.pack(pady=10)

    def create_card_widget(self, card, hidden=False):
        """Create a visual representation of a card"""
        if hidden:
            card_frame = tk.Frame(self.dealer_cards_frame, width=80, height=120,
                                  bg='#2C3E50', relief=tk.RAISED, bd=2)
            card_frame.pack_propagate(False)
            card_frame.pack(side=tk.LEFT, padx=5)

            tk.Label(card_frame, text="?", font=('Arial', 40, 'bold'),
                     fg='white', bg='#2C3E50').place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        else:
            parent = self.player_cards_frame if card in self.player_hand.cards else self.dealer_cards_frame

            # Determine card color
            color = 'red' if card.suit in ['Hearts', 'Diamonds'] else 'black'

            card_frame = tk.Frame(parent, width=80, height=120,
                                  bg='white', relief=tk.RAISED, bd=2)
            card_frame.pack_propagate(False)
            card_frame.pack(side=tk.LEFT, padx=5)

            tk.Label(card_frame, text=card.get_display_name(),
                     font=('Arial', 10, 'bold'),
                     fg=color, bg='white').place(relx=0.5, rely=0.5, anchor=tk.CENTER)

    def clear_cards_display(self):
        """Clear all card displays"""
        for widget in self.player_cards_frame.winfo_children():
            widget.destroy()
        for widget in self.dealer_cards_frame.winfo_children():
            widget.destroy()

    def update_display(self):
        """Update the display with current hand values and cards"""
        self.clear_cards_display()

        # Display player cards
        for card in self.player_hand.cards:
            self.create_card_widget(card)

        # Display dealer cards
        for i, card in enumerate(self.dealer_hand.cards):
            if i == 0 and self.dealer_hidden:
                self.create_card_widget(card, hidden=True)
            else:
                self.create_card_widget(card)

        # Update value labels
        self.player_value_label.config(text=f"Value: {self.player_hand.value}")

        if self.dealer_hidden and len(self.dealer_hand.cards) > 0:
            visible_value = sum(card.value() for card in self.dealer_hand.cards[1:])
            self.dealer_value_label.config(text=f"Value: {visible_value} + ?")
        else:
            self.dealer_value_label.config(text=f"Value: {self.dealer_hand.value}")

        # Update chips and bet display
        self.chips_label.config(text=f"Chips: ${self.player_chips}")
        self.bet_label.config(text=f"Current Bet: ${self.current_bet}")

    def deal_cards(self):
        """Deal initial cards"""
        try:
            bet_amount = int(self.bet_entry.get())
            if bet_amount <= 0:
                messagebox.showerror("Invalid Bet", "Bet must be greater than 0!")
                return
            if bet_amount > self.player_chips:
                messagebox.showerror("Insufficient Chips", "You don't have enough chips!")
                return
        except ValueError:
            messagebox.showerror("Invalid Bet", "Please enter a valid number!")
            return

        self.current_bet = bet_amount
        self.player_chips -= bet_amount

        # Clear hands
        self.player_hand.clear()
        self.dealer_hand.clear()

        # Deal initial cards
        for _ in range(2):
            self.player_hand.add_card(self.deck.deal_card())
            self.dealer_hand.add_card(self.deck.deal_card())

        self.game_in_progress = True
        self.dealer_hidden = True

        # Update button states
        self.deal_button.config(state=tk.DISABLED)
        self.hit_button.config(state=tk.NORMAL)
        self.stand_button.config(state=tk.NORMAL)

        self.update_display()

        # Check for blackjack
        if self.player_hand.value == 21:
            self.message_label.config(text="BLACKJACK! Standing automatically.")
            self.root.after(1000, self.stand)
        else:
            self.message_label.config(text="Your turn! Hit or Stand?")

    def hit(self):
        """Player hits"""
        self.player_hand.add_card(self.deck.deal_card())
        self.update_display()

        if self.player_hand.value > 21:
            self.message_label.config(text="BUST! You went over 21!")
            self.end_game()
        elif self.player_hand.value == 21:
            self.message_label.config(text="21! Standing automatically.")
            self.root.after(1000, self.stand)

    def stand(self):
        """Player stands, dealer plays"""
        self.dealer_hidden = False
        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)

        self.update_display()
        self.message_label.config(text="Dealer's turn...")

        self.dealer_play()

    def dealer_play(self):
        """Dealer plays automatically"""
        if self.dealer_hand.value < 17:
            self.root.after(1000, self.dealer_hit)
        else:
            self.root.after(1000, self.determine_winner)

    def dealer_hit(self):
        """Dealer takes a card"""
        self.dealer_hand.add_card(self.deck.deal_card())
        self.update_display()

        if self.dealer_hand.value > 21:
            self.message_label.config(text="Dealer busts!")
            self.root.after(1000, self.determine_winner)
        else:
            self.dealer_play()

    def determine_winner(self):
        """Determine winner and update chips"""
        player_value = self.player_hand.value
        dealer_value = self.dealer_hand.value

        # Check for blackjacks
        player_blackjack = (player_value == 21 and len(self.player_hand.cards) == 2)
        dealer_blackjack = (dealer_value == 21 and len(self.dealer_hand.cards) == 2)

        if player_value > 21:
            result = "You busted! Dealer wins!"
            # Bet already deducted
        elif dealer_value > 21:
            result = "Dealer busted! You win!"
            self.player_chips += self.current_bet * 2
        elif player_blackjack and not dealer_blackjack:
            result = "BLACKJACK! You win!"
            self.player_chips += int(self.current_bet * 2.5)  # 3:2 payout
        elif dealer_blackjack and not player_blackjack:
            result = "Dealer has blackjack! You lose!"
            # Bet already deducted
        elif player_blackjack and dealer_blackjack:
            result = "Both have blackjack! Push!"
            self.player_chips += self.current_bet  # Return bet
        elif player_value > dealer_value:
            result = "You win!"
            self.player_chips += self.current_bet * 2
        elif player_value < dealer_value:
            result = "Dealer wins!"
            # Bet already deducted
        else:
            result = "Push! It's a tie!"
            self.player_chips += self.current_bet  # Return bet

        self.message_label.config(text=result)
        self.end_game()

        # Check if player is out of chips
        if self.player_chips <= 0:
            messagebox.showinfo("Game Over", "You're out of chips! Starting new game with $1000.")
            self.player_chips = 1000

    def end_game(self):
        """End current game"""
        self.game_in_progress = False
        self.current_bet = 0

        # Reset button states
        self.deal_button.config(state=tk.NORMAL)
        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)

        # Clear bet entry
        self.bet_entry.delete(0, tk.END)

        self.update_display()

    def new_game(self):
        """Start a completely new game"""
        self.player_chips = 1000
        self.current_bet = 0
        self.player_hand.clear()
        self.dealer_hand.clear()
        self.deck = Deck()

        self.clear_cards_display()
        self.bet_entry.delete(0, tk.END)

        self.deal_button.config(state=tk.NORMAL)
        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)

        self.message_label.config(text="New game started! Place your bet and click Deal.")
        self.update_display()


def main():
    root = tk.Tk()
    game = BlackjackGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()