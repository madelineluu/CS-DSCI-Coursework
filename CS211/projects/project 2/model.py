"""
The game state and logic (model component) of 512, 
a game based on 2048 with a few changes. 
This is the 'model' part of the model-view-controller
construction plan.  It must NOT depend on any
particular view component, but it produces event 
notifications to trigger view updates. 
"""

from game_element import GameElement, GameEvent, EventKind
from typing import List, Tuple, Optional
import random

# Configuration constants
GRID_SIZE = 4

class Vec():
    """A Vec is an (x,y) or (row, column) pair that
    represents distance along two orthogonal axes.
    Interpreted as a position, a Vec represents
    distance from (0,0).  Interpreted as movement,
    it represents distance from another position.
    Thus we can add two Vecs to get a Vec.
    """
    #Fixme:  We need a constructor, and __add__ method, and __eq__.
    def __init__(self, x:int, y:int) -> None:
        self.x = x
        self.y = y

    def __add__(self, other:'Vec') -> 'Vec':
        return Vec(self.x + other.x, self.y + other.y)
    
    def __eq__(self, other: 'Vec') -> bool:
        return self.x == other.x and self.y == other.y
    


class Tile(GameElement):
    """A slidy numbered thing."""

    def __init__(self, pos: Vec, value: int):
        super().__init__()
        self.row = pos.x
        self.col = pos.y
        self.value = value
    

    def __eq__(self, other: "Tile") -> bool:
        return self.value == other.value

    def move_to(self, new_pos: Vec):
        self.row = new_pos.x
        self.col = new_pos.y
        self.notify_all(GameEvent(EventKind.tile_updated, self))
    
    def merge(self, other: "Tile"):
        # This tile incorporates the value of the other tile
        self.value = self.value + other.value
        self.notify_all(GameEvent(EventKind.tile_updated, self))
        # The other tile has been absorbed.  Resistance was futile.
        other.notify_all(GameEvent(EventKind.tile_removed, other))


class Board(GameElement):
    """The game grid.  Inherits 'add_listener' and 'notify_all'
    methods from game_element.GameElement so that the game
    can be displayed graphically.
    """
    def __init__(self, rows = GRID_SIZE, cols = GRID_SIZE):
        super().__init__()
        self.rows = rows
        self.cols = cols
        self.tiles = []
        self.tiles = [ [None for i in range(self.cols)] for i in range(self.rows)]  # FIXME: a grid holds a matrix of tiles


    def __getitem__(self, pos: Vec) -> Tile:
        return self.tiles[pos.x][pos.y]


    def __setitem__(self, pos: Vec, tile: Tile):
        self.tiles[pos.x][pos.y] = tile


    def has_empty(self) -> bool:
        """Is there at least one grid element without a tile?"""
        for row in self.tiles:
            for col in row:
                if col is None:
                    return True
        return False                
        # FIXME: Should return True if there is some element with value None


    def place_tile(self):
        """Place a tile on a randomly chosen empty square."""
        while True:
            x = random.randint(0, self.rows - 1)
            y = random.randint(0, self.cols - 1)
            
            if self[x][y] == None:
                self[x][y] = Tile(Vec(x, y), 2)
                break
            
        #FIXME


    def score(self) -> int:
        """Calculate a score from the board.
        (Differs from classic 1024, which calculates score
        based on sequence of moves rather than state of
        board.
        """
        score = 0
        for row in self.tiles:
            for tile in row:
                if tile is not None:
                    score += tile.value
        return score


# # to_list method converts Board's content to a list. Use this info to write from_list method
#     def to_list(self) -> List[List[int]]:
#         """Test scaffolding: represent each Tile by its
#         integer value and empty positions as 0
#         """
#         result = [ ]
#         for row in self.tiles:
#             row_values = []
#             for tile in row:
#                 if tile is None:
#                     row_values.append(0)
#                 else:
#                     row_values.append(tile.value)
#             result.append(row_values)
#         return result

    # def from_list(self, values: List[List[int]]):
    #     """Converts a list to a Board"""
    #     self.rows = len(values)
    #     self.cols = len(values[0])
    #     self.tiles = [[Tile() if val is not None else None for val in row] for row in values]

    # def from_list(self, values: List[List[int]]):
    #         """Test scaffolding: set board tiles to the
    #         given values, where 0 represents an empty space.
    #         """
    #         for row in range(len(values)):
    #             for col in range(len(values[row])):
    #                 if values[row][col] == 0:
    #                     self.tiles[row][col] = None
    #                 else:
    #                     self.tiles[row][col] = Tile(Vec(row, col), values[row][col])

    def to_list(self) -> List[List[int]]:
        """Test scaffolding: represent each Tile by its
        integer value and empty positions as 0
        """
        result = [ ]
        for row in self.tiles:
            row_values = []
            for col in row:
                if col is None:
                    row_values.append(0)
                else:
                    row_values.append(col.value)
            result.append(row_values)
        return result
    
    def from_list(self, values: List[List[int]]):
        """Test scaffolding: set board tiles to the
        given values, where 0 represents an empty space.
        """
        for row in range(len(values)):
            for col in range(len(values[row])):
                if values[row][col] == 0:
                    self.tiles[row][col] = None
                else:
                    self.tiles[row][col] = Tile(Vec(row, col), values[row][col])

    def in_bounds(self, pos: Vec) -> bool:
        """Is position (pos.x, pos.y) a legal position on the board?"""

        return 0 <= pos.x < self.rows and 0 <= pos.y < self.cols


    def slide(self, pos: Vec,  dir: Vec):
        """Slide tile at row,col (if any)
        in direction (dx,dy) until it bumps into
        another tile or the edge of the board.
        """
        if self[pos] is None:
            return
        while True:
            new_pos = pos + dir
            if not self.in_bounds(new_pos):
                break
            if self[new_pos] is None:
                self._move_tile(pos, new_pos)
            elif self[pos] == self[new_pos]:
                self[pos].merge(self[new_pos])
                self._move_tile(pos, new_pos)
                break  # Stop moving when we merge with another tile
            else:
                # Stuck against another tile
                break
            pos = new_pos



    def _move_tile(self, old_pos: Vec, new_pos: Vec):
        """Move a tile from old_pos to new_pos."""
        self[old_pos].move_to(new_pos)
        self[new_pos] = self[old_pos]
        self[old_pos] = None

    # Call slide method to define tile movements in all directions

    def right(self):
        for row in range(self.rows):
            for col in reversed(range(self.cols)):
                self.slide(Vec(row, col), Vec(0, 1))
    
    def left(self):
        for row in range(self.rows):
            for col in range(self.cols):
                self.slide(Vec(row, col), Vec(0, -1))
    
    def up(self):
        for row in range(self.rows):
            for col in range(self.cols):
                self.slide(Vec(row, col), Vec(-1, 0))

    def down(self):
        for row in reversed(range(self.rows)):
            for col in range(self.cols):
                self.slide(Vec(row, col), Vec(1, 0))
