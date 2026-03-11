import unittest
from quago.board import Board
from quago.tile import Tile

class TestBoard(unittest.TestCase):

    def setUp(self):
        self.board = Board()
        self.tile1 = Tile(1)
        self.tile2 = Tile(2)
        self.canonical_tile = Tile(1)

    def test_place_and_get_tile(self):
        self.assertIsNone(self.board.get_tile(0, 0))
        self.board.place_tile(self.tile1, 0, 0, 1, self.canonical_tile)
        
        retrieved_tile = self.board.get_tile(0, 0)
        self.assertIsNotNone(retrieved_tile)
        self.assertEqual(retrieved_tile.edges, self.tile1.edges)

        # Test getting owner
        self.assertEqual(self.board.get_owner(0, 0), 1)

        # Test placing on an occupied cell
        with self.assertRaises(ValueError):
            self.board.place_tile(self.tile2, 0, 0, 2, self.canonical_tile)

    def test_remove_tile(self):
        self.board.place_tile(self.tile1, 0, 0, 1, self.canonical_tile)
        self.assertIsNotNone(self.board.get_tile(0, 0))
        
        self.board.remove_tile(0, 0)
        self.assertIsNone(self.board.get_tile(0, 0))
        self.assertIsNone(self.board.get_owner(0, 0))

    def test_get_neighbors(self):
        self.board.place_tile(Tile(1), 0, 0, 1, Tile(1)) # Center
        self.board.place_tile(Tile(2), 0, 1, 2, Tile(2)) # Top
        self.board.place_tile(Tile(3), 1, 0, 1, Tile(3)) # Right
        
        neighbors = self.board.get_neighbors(0, 0)
        
        # Expected neighbors
        self.assertIsNotNone(neighbors[0]) # Top
        self.assertEqual(neighbors[0].edges, 2)
        self.assertIsNotNone(neighbors[1]) # Right
        self.assertEqual(neighbors[1].edges, 3)
        
        # Expected empty neighbors
        self.assertIsNone(neighbors[2]) # Bottom
        self.assertIsNone(neighbors[3]) # Left

    def test_valid_placements(self):
        # On an empty board, (0,0) should be a valid placement
        placements = self.board.get_valid_placements(Tile(15)) # 1111
        # The return format is (x, y, rotated_edges)
        self.assertEqual(len(placements), 1)
        self.assertEqual(placements[0], (0, 0, 15))

        # Place a tile and check for adjacent placements
        # Tile is 0001 (shaded Left)
        self.board.place_tile(Tile(1), 0, 0, 1, Tile(1))
        
        # We want to place tile 0010 (shaded Bottom)
        placements = self.board.get_valid_placements(Tile(2))
        
        # It can be placed to the right (1,0) if rotated to 1000 (8)
        # It can be placed above (0,1) if rotated to 0010 (2)
        # It can be placed below (0,-1) if rotated to 0100 (4)
        # It cannot be placed to the left (-1,0) because edges 1 and 2 don't match
        
        placement_coords = {(p[0], p[1]) for p in placements}
        self.assertIn((1, 0), placement_coords)
        self.assertIn((0, 1), placement_coords)
        self.assertIn((0, -1), placement_coords)
        self.assertIn((-1, 0), placement_coords) # This placement IS valid with rotation

if __name__ == '__main__':
    unittest.main()
