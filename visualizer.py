from quago.board import Board

def visualize_board(board: Board):
    if not board.tiles:
        print("[Empty Board]")
        return

    coords = board.tiles.keys()
    min_x = min(c[0] for c in coords)
    max_x = max(c[0] for c in coords)
    min_y = min(c[1] for c in coords)
    max_y = max(c[1] for c in coords)

    print("-" * ((max_x - min_x + 1) * 4))
    # Y-axis is inverted in terminal output, so we iterate from max_y down to min_y
    for y in range(max_y, min_y - 1, -1):
        line1 = ""
        line2 = ""
        line3 = ""
        for x in range(min_x, max_x + 1):
            tile = board.get_tile(x, y)
            owner = board.get_owner(x, y)
            if tile:
                edges = tile.edges
                # side 0 (Top):    (edges >> 3) & 1
                # side 1 (Right):  (edges >> 2) & 1
                # side 2 (Bottom): (edges >> 1) & 1
                # side 3 (Left):   (edges >> 0) & 1
                top    = ' ^ ' if (edges >> 3) & 1 else '   '
                right  = '>' if (edges >> 2) & 1 else ' '
                bottom = ' v ' if (edges >> 1) & 1 else '   '
                left   = '<' if (edges >> 0) & 1 else ' '
                center = 'O' if owner == 1 else 'X'
                
                line1 += top
                line2 += f"{left}{center}{right}"
                line3 += bottom
            else:
                # Represent empty, playable spaces with a dot
                line1 += '   '
                line2 += ' . '
                line3 += '   '
            
            line1 += ' '
            line2 += ' '
            line3 += ' '

        print(line1)
        print(line2)
        print(line3)
        print()
    print("-" * ((max_x - min_x + 1) * 4))
