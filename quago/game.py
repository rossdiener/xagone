
from typing import List, Tuple, Dict
from quago.board import Board
from quago.tile import Tile, get_all_tiles

class Game:
    def __init__(self):
        self.board = Board()
        self.player1_hand = get_all_tiles()
        self.player2_hand = get_all_tiles()
        self.current_player = 1

    def is_game_over(self) -> bool:
        if not self.player1_hand and not self.player2_hand:
            return True
        return not self.get_all_valid_moves_for_current_player()

    def get_all_valid_moves_for_current_player(self) -> List[Tuple[Tile, int, int, int]]:
        hand = self.player1_hand if self.current_player == 1 else self.player2_hand
        all_moves = []
        for tile in hand:
            placements = self.board.get_valid_placements(tile)
            for x, y, edges in placements:
                all_moves.append((tile, x, y, edges))
        return all_moves

    def make_move(self, tile: Tile, x: int, y: int, edges: int):
        # Place tile
        placed_tile = Tile(edges)
        self.board.place_tile(placed_tile, x, y, self.current_player, tile)
        
        # Process captures
        neighbor_coords = [(x, y + 1), (x + 1, y), (x, y - 1), (x - 1, y)]
        for cx, cy in neighbor_coords:
            if not self.board.get_tile(cx, cy):
                continue

            if all(self.board.get_neighbors(cx, cy).values()):
                tile_info = self.board.get_tile_info(cx, cy)
                if not tile_info: continue
                _, owner, canonical_tile = tile_info
                
                hand_to_return = self.player1_hand if owner == 1 else self.player2_hand
                hand_to_return.append(canonical_tile)
                self.board.remove_tile(cx, cy)

        # Remove played tile from hand
        hand = self.player1_hand if self.current_player == 1 else self.player2_hand
        for i, t in enumerate(hand):
            if t is tile:
                hand.pop(i)
                break
        
        # Switch player
        self.current_player = 2 if self.current_player == 1 else 1

    def get_scores(self) -> Dict[int, int]:
        scores = {1: 0, 2: 0}
        for (x, y), tile_info in self.board.tiles.items():
            placed_tile, owner, _ = tile_info
            # Only check neighbors in two directions (e.g., Top and Right) to avoid double-counting.
            neighbor_coords_map = {0: (x, y + 1), 1: (x + 1, y)} # 0:Top, 1:Right
            for side, coords in neighbor_coords_map.items():
                neighbor_tile = self.board.get_tile(coords[0], coords[1])
                if neighbor_tile:
                    neighbor_owner = self.board.get_owner(coords[0], coords[1])
                    
                    my_edge_is_shaded = ((placed_tile.edges >> (3 - side)) & 1) == 1
                    
                    # Check the neighbor's corresponding edge
                    opposite_side = (side + 2) % 4
                    neighbor_edge_is_shaded = ((neighbor_tile.edges >> (3 - opposite_side)) & 1) == 1
                    
                    if my_edge_is_shaded and neighbor_edge_is_shaded and neighbor_owner == owner:
                         scores[owner] += 1
        return scores

    def get_winner(self):
        if not self.is_game_over():
            return None
        scores = self.get_scores()
        if scores[1] > scores[2]:
            return 1
        elif scores[2] > scores[1]:
            return 2
        else:
            return 0 # Draw