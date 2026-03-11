
class Tile:
    def __init__(self, edges: int):
        if not 0 <= edges < 16:
            raise ValueError("Edges must be a 4-bit integer (0-15)")
        self.edges = edges

    def __repr__(self):
        return f"Tile({self.edges:04b})"

    def rotate(self, steps: int):
        steps = steps % 4
        rotated_edges = ((self.edges << steps) | (self.edges >> (4 - steps))) & 0b1111
        return Tile(rotated_edges)

    def matches(self, other_tile: 'Tile', side: int) -> bool:
        # side is 0:Top, 1:Right, 2:Bottom, 3:Left
        opposite_side = (side + 2) % 4
        
        my_bit = (self.edges >> (3 - side)) & 1
        other_bit = (other_tile.edges >> (3 - opposite_side)) & 1
        
        return my_bit == other_bit

def get_rotationally_unique_tiles():
    seen_edges = set()
    unique_tiles = []
    for i in range(16):
        if i in seen_edges:
            continue
        
        tile = Tile(i)
        unique_tiles.append(tile)
        
        # Add all rotations to the seen set
        for j in range(4):
            seen_edges.add(tile.rotate(j).edges)
            
    return unique_tiles

def get_all_tiles():
    return get_rotationally_unique_tiles()
