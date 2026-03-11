import unittest
from quago.game import Game
from quago.tile import Tile

class TestGame(unittest.TestCase):

    def setUp(self):
        self.game = Game()

    def test_initialization_and_player_turn(self):
        self.assertEqual(len(self.game.player1_hand), 6)
        self.assertEqual(len(self.game.player2_hand), 6)
        self.assertEqual(self.game.current_player, 1)
        
        # Test player switching
        tile_to_play = self.game.player1_hand[0]
        self.game.make_move(tile_to_play, 0, 0, tile_to_play.edges)
        self.assertEqual(self.game.current_player, 2)
        
        tile_to_play = self.game.player2_hand[0]
        self.game.make_move(tile_to_play, 0, 1, tile_to_play.edges)
        self.assertEqual(self.game.current_player, 1)

    def test_scoring_for_own_shaded_connections_only(self):
        # P1 places 0001 (shaded L) at (0,0)
        p1_tile1 = next(t for t in self.game.player1_hand if t.edges == 1)
        self.game.make_move(p1_tile1, 0, 0, 1)
        
        # P2 places 0100 (shaded R) at (1,0). This is a valid shaded-to-shaded match,
        # but between opponents, so it should not score for P2.
        p2_tile1 = next(t for t in self.game.player2_hand if t.edges == 1) # Canonical 0001
        self.game.make_move(p2_tile1, 1, 0, 4) # Rotated to 0100
        
        # P1 places 0011 (shaded B,L) rotated to 1100 (shaded T,R) at (-1,0).
        # This creates a shaded-to-shaded connection with P1's own tile at (0,0).
        p1_tile2 = next(t for t in self.game.player1_hand if t.edges == 3)
        self.game.make_move(p1_tile2, -1, 0, 12) # 12 is 1100
        
        scores = self.game.get_scores()
        self.assertEqual(scores[1], 1, "Player 1 should score 1 point for their own connection.")
        self.assertEqual(scores[2], 0, "Player 2 should score 0 points for connecting to an opponent.")

    def test_no_scoring_for_unshaded_connections(self):
        # P1 places 1110 (unshaded L) at (0,0)
        p1_tile1 = next(t for t in self.game.player1_hand if t.edges == 7) # Canonical 0111
        self.game.make_move(p1_tile1, 0, 0, 14) # Rotated to 1110

        # P2 turn
        p2_tile = self.game.player2_hand[0]
        self.game.make_move(p2_tile, 5, 5, p2_tile.edges)

        # P1 places 1011 (unshaded R) at (-1,0).
        # This creates a valid UNshaded-to-UNshaded connection. Score should be 0.
        p1_tile2 = next(t for t in self.game.player1_hand if t.edges == 7) # Rotated from 0111
        self.game.make_move(p1_tile2, -1, 0, 11) # Rotated to 1011
        
        scores = self.game.get_scores()
        self.assertEqual(scores[1], 0, "No points should be awarded for unshaded connections.")

    def test_capture_returns_tile_and_rescinds_score(self):
        # SETUP:
        # P1 plays two tiles that connect and score 1 point. Tile at (0,0) will be captured.
        p1_scoring_tile = next(t for t in self.game.player1_hand if t.edges == 3)
        self.game.make_move(p1_scoring_tile, -1, 0, 12)
        p1_tile_to_be_captured = next(t for t in self.game.player1_hand if t.edges == 1)
        self.game.make_move(p1_tile_to_be_captured, 0, 0, 1)
        self.assertEqual(self.game.get_scores()[1], 1, "Initial score should be 1.")
        
        p1_hand_size_before_capture = len(self.game.player1_hand)

        # P1 plays two more irrelevant tiles
        self.game.make_move(self.game.player1_hand[0], 5, 5, 0)
        self.game.make_move(self.game.player1_hand[0], 6, 6, 0)
        
        # P2 surrounds the tile at (0,0)
        self.game.make_move(self.game.player2_hand[0], 1, 0, 0)
        self.game.make_move(self.game.player2_hand[0], 0, 1, 0)
        self.game.make_move(self.game.player2_hand[0], 0, -1, 0) # This is the final capturing move

        # ASSERT: Check that the tile at (0,0) is gone
        self.assertIsNone(self.game.board.get_tile(0, 0), "Captured tile should be removed.")
        
        # ASSERT: Check score was rescinded
        self.assertEqual(self.game.get_scores()[1], 0, "P1's score should be 0 after capture.")
        
        # ASSERT: Check tile was returned to P1's hand
        self.assertEqual(len(self.game.player1_hand), p1_hand_size_before_capture + 1)
        self.assertTrue(any(t.edges == 1 for t in self.game.player1_hand), "Captured tile should be back in hand.")

    def test_self_capture_is_possible(self):
        # P1 places a tile to be captured at (0,0)
        tile_to_capture = self.game.player1_hand[0]
        self.game.make_move(tile_to_capture, 0, 0, 0)
        
        # P2 plays elsewhere
        self.game.make_move(self.game.player2_hand[0], 5, 5, 0)
        
        # P1 surrounds their OWN tile
        self.game.make_move(self.game.player1_hand[0], 0, 1, 0)
        self.game.make_move(self.game.player2_hand[0], 6, 6, 0)
        self.game.make_move(self.game.player1_hand[0], 1, 0, 0)
        self.game.make_move(self.game.player2_hand[0], 7, 7, 0)
        
        p1_hand_size_before_capture = len(self.game.player1_hand)
        self.game.make_move(self.game.player1_hand[0], -1, 0, 0) # Final surrounding move
        
        self.assertIsNone(self.game.board.get_tile(0, 0), "Tile should be removed after self-capture.")
        self.assertEqual(len(self.game.player1_hand), p1_hand_size_before_capture + 1, "Tile should be returned to hand after self-capture.")
        
if __name__ == '__main__':
    unittest.main()
