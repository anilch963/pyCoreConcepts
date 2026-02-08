name='tester'
print(f'Running tests as {name}')

import unittest
from mani import change_choices, determine_winner
from unittest.mock import patch
class TestRockPaperScissors(unittest.TestCase):

    @patch('builtins.input', side_effect=['rock', 'paper', 'scissors', 'invalid', 'rock'])
    def test_change_choices(self, mock_input):
        self.assertEqual(change_choices(), 'rock')
        self.assertEqual(change_choices(), 'paper')
        self.assertEqual(change_choices(), 'scissors')
        self.assertEqual(change_choices(), 'rock')  # after invalid input

    def test_determine_winner(self):
        self.assertEqual(determine_winner('rock', 'scissors'), "You win!")
        self.assertEqual(determine_winner('rock', 'paper'), "Computer wins!")
        self.assertEqual(determine_winner('paper', 'rock'), "You win!")
        self.assertEqual(determine_winner('paper', 'scissors'), "Computer wins!")
        self.assertEqual(determine_winner('scissors', 'paper'), "You win!")
        self.assertEqual(determine_winner('scissors', 'rock'), "Computer wins!")
        self.assertEqual(determine_winner('rock', 'rock'), "It's a tie!")
        self.assertEqual(determine_winner('paper', 'paper'), "It's a tie!")
        self.assertEqual(determine_winner('scissors', 'scissors'), "It's a tie!")
        
if __name__ == '__main__':
    unittest.main()
