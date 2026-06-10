"""Unit tests to test functionality of project.
"""

import unittest
from module import artist_score, increment_artist_score, find_winner, calculate_percentages 

class TestPopStarQuiz(unittest.TestCase):

    def setUp(self):
        for artist in artist_score:
            artist_score[artist] = 0

    def test_increment_artist_score_taylor(self):
        """Test that selecting option 1 increases Taylor Swift score."""
        increment_artist_score(1)
        self.assertEqual(artist_score["Taylor Swift"], 1)

    def test_increment_artist_score_multiple(self):
        """Test multiple increments work correctly."""
        increment_artist_score(2) 
        increment_artist_score(2)
        self.assertEqual(artist_score["Olivia Rodrigo"], 2)

    def test_calculate_percentages(self):
        """Test percentage calculation is correct."""
        artist_score["Taylor Swift"] = 3
        artist_score["Olivia Rodrigo"] = 1
    
        percentages = calculate_percentages()
    
        self.assertEqual(percentages["Taylor Swift"], 75.0)
        self.assertEqual(percentages["Olivia Rodrigo"], 25.0)
        
    def test_find_winner_clear_winner(self):
        """Test find_winner returns artist with highest score."""
        artist_score["Beyonce"] = 5
        artist_score["Taylor Swift"] = 2

        self.assertEqual(find_winner(), "Beyonce")

    
    def test_find_winner_tie(self):
        """Test tie case returns one of the highest scoring artists."""
        artist_score["Taylor Swift"] = 3
        artist_score["Olivia Rodrigo"] = 3

        result = find_winner()
        self.assertIn(result, ["Taylor Swift", "Olivia Rodrigo"])


if __name__ == "__main__":
    unittest.main()           
    