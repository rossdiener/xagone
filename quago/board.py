
from typing import Dict, Tuple, Optional
from quago.tile import Tile

# A TileInfo object stores all data for a placed tile
# (rotated_tile, owner_id, canonical_tile_form)
TileInfo = Tuple[Tile, int, Tile]

class Board:
    def __init__(self):
        self.tiles: Dict[Tuple[int, int], TileInfo] = {}

    def __repr__(self):
        return f"Board({len(self.tiles)} tiles)"

    def place_tile(self, tile: Tile, x: int, y: int, player: int, canonical_tile: Tile):
        if (x, y) in self.tiles:
            raise ValueError("Cell is already occupied")
        self.tiles[(x, y)] = (tile, player, canonical_tile)

    def remove_tile(self, x: int, y: int):
        if (x, y) in self.tiles:
            del self.tiles[(x, y)]

    def get_tile_info(self, x: int, y: int) -> Optional[TileInfo]:
        return self.tiles.get((x, y))

    def get_tile(self, x: int, y: int) -> Optional[Tile]:
        tile_info = self.get_tile_info(x, y)
        return tile_info[0] if tile_info else None
    
    def get_owner(self, x: int, y: int) -> Optional[int]:
        tile_info = self.get_tile_info(x, y)
        return tile_info[1] if tile_info else None

    def get_neighbors(self, x: int, y: int) -> Dict[int, Optional[Tile]]:
        # Directions: 0:Top, 1:Right, 2:Bottom, 3:Left
        directions = [(x, y + 1), (x + 1, y), (x, y - 1), (x - 1, y)]
        neighbors = {}
        for i, (nx, ny) in enumerate(directions):
            neighbors[i] = self.get_tile(nx, ny)
        return neighbors
    
    def get_valid_placements(self, tile: Tile):
        if not self.tiles:
            return [(0, 0, tile.edges)]

        valid_placements = set()
        
        empty_locations = set()
        for (x, y) in self.tiles.keys():
            for side in range(4):
                neighbor_coords = self._get_neighbor_coords(x, y, side)
                if neighbor_coords not in self.tiles:
                    empty_locations.add(neighbor_coords)
        
        for x, y in empty_locations:
            for rotation in range(4):
                rotated_tile = tile.rotate(rotation)
                if self._is_valid_placement(rotated_tile, x, y):
                    valid_placements.add((x, y, rotated_tile.edges))
        return list(valid_placements)

    def _get_neighbor_coords(self, x: int, y: int, side: int):
        # Directions: 0:Top, 1:Right, 2:Bottom, 3:Left
        if side == 0: return (x, y + 1)
        if side == 1: return (x + 1, y)
        if side == 2: return (x, y - 1)
        if side == 3: return (x - 1, y)
        raise ValueError("Invalid side")

    def _is_valid_placement(self, tile: Tile, x: int, y: int) -> bool:
        if (x, y) in self.tiles:
            return False

        neighbors = self.get_neighbors(x, y)
        
        if self.tiles and not any(neighbors.values()):
            return False

        for side, neighbor_tile in neighbors.items():
            if neighbor_tile:
                if not tile.matches(neighbor_tile, side):
                    return False
        return True
