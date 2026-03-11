import unittest
from quago.tile import Tile, get_rotationally_unique_tiles

class TestTile(unittest.TestCase):

    def test_tile_creation(self):
        tile = Tile(5) # 0101
        self.assertEqual(tile.edges, 5)
        with self.assertRaises(ValueError):
            Tile(16)
        with self.assertRaises(ValueError):
            Tile(-1)

    def test_tile_rotation(self):
        tile = Tile(1) # 0001
        self.assertEqual(tile.rotate(0).edges, 1) # 0001
        self.assertEqual(tile.rotate(1).edges, 2) # 0010
        self.assertEqual(tile.rotate(2).edges, 4) # 0100
        self.assertEqual(tile.rotate(3).edges, 8) # 1000
        self.assertEqual(tile.rotate(4).edges, 1) # 0001 (full circle)
        self.assertEqual(tile.rotate(-1).edges, 8) # 1000 (reverse)

        # Test a symmetric tile
        sym_tile = Tile(5) # 0101
        self.assertEqual(sym_tile.rotate(1).edges, 10) # 1010
        self.assertEqual(sym_tile.rotate(2).edges, 5)  # 0101

    def test_tile_matching(self):
        # Tile 1: 0011 (Top, Right unshaded; Bottom, Left shaded)
        tile1 = Tile(3)
        # Tile 2: 1100 (Top, Right shaded; Bottom, Left unshaded)
        tile2 = Tile(12)
        # Tile 3: 0101 (Top, Bottom unshaded; Right, Left shaded)
        tile3 = Tile(5)

        # tile1 is to the left of tile2
        # tile1's right edge (side 1) should match tile2's left edge (side 3)
        self.assertTrue(tile1.matches(tile2, 1))

        # tile1 is above tile3
        # tile1's bottom edge (side 2) should match tile3's top edge (side 0)
        self.assertFalse(tile1.matches(tile3, 2)) # Shaded (1) vs Unshaded (0)
        
        # Test matching with self
        self.assertFalse(tile1.matches(tile1, 0)) # Unshaded vs Shaded
        
    def test_get_rotationally_unique_tiles(self):
        tiles = get_rotationally_unique_tiles()
        self.assertEqual(len(tiles), 6)
        
        # Check that the canonical forms are present
        edge_values = {t.edges for t in tiles}
        self.assertIn(0, edge_values)  # 0000
        self.assertIn(1, edge_values)  # 0001 -> 1,2,4,8
        self.assertIn(3, edge_values)  # 0011 -> 3,6,12,9
        self.assertIn(5, edge_values)  # 0101 -> 5,10
        self.assertIn(7, edge_values)  # 0111 -> 7,14,13,11
        self.assertIn(15, edge_values) # 1111

if __name__ == '__main__':
    unittest.main()
