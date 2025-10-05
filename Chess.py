class Piece:
    """Base class for chess pieces."""
    def __init__(self, color):
        self.color = color  # 'white' or 'black'

    def valid_moves(self, position, board):
        """This method should be implemented by subclasses."""
        return []
    
    def value():
        return 0


class King(Piece):
    def valid_moves(self, position, board):
        x, y = position
        moves = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
        return [(nx, ny) for nx, ny in moves if board.is_valid_position((nx, ny))]
    def value():
        return 1000
    def symbol(self):
        return ("\u2654",  "\u265A")[self.color == 'black']

class Queen(Piece):
    def valid_moves(self, position, board):
        return Rook(self.color).valid_moves(position, board) + Bishop(self.color).valid_moves(position, board)
    def value():
        return 10
    def symbol(self):
        return ("\u2655",  "\u265B")[self.color == 'black']


class Rook(Piece):
    def valid_moves(self, position, board):
        x, y = position
        moves = []
        for dx in (-1, 1):
            for i in range(1, 8):
                nx, ny = x + i * dx, y
                if not board.is_valid_position((nx, ny)):
                    break
                moves.append((nx, ny))
        for dy in (-1, 1):
            for i in range(1, 8):
                nx, ny = x, y + i * dy
                if not board.is_valid_position((nx, ny)):
                    break
                moves.append((nx, ny))
        return moves
    def value():
        return 5
    def symbol(self):
        return ("\u2656",  "\u265C")[self.color == 'black']

class Bishop(Piece):
    def valid_moves(self, position, board):
        x, y = position
        moves = []
        for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            for i in range(1, 8):
                nx, ny = x + i * dx, y + i * dy
                if not board.is_valid_position((nx, ny)):
                    break
                moves.append((nx, ny))
        return moves
    def value():
        return 3
    def symbol(self):
        return ("\u2657",  "\u265D")[self.color == 'black']


class Knight(Piece):
    def valid_moves(self, position, board):
        x, y = position
        moves = [(x + dx, y + dy) for dx, dy in [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]]
        return [(nx, ny) for nx, ny in moves if board.is_valid_position((nx, ny))]
    def value():
        return 3
    def symbol(self):
        return ("\u2658",  "\u265E")[self.color == 'black']
    
    
class Pawn(Piece):
    def valid_moves(self, position, board):
        x, y = position
        direction = 1 if self.color == 'white' else -1
        moves = [(x + direction, y)]
        if (self.color == 'white' and x == 1) or (self.color == 'black' and x == 6):
            moves.append((x + 2 * direction, y))
        return [(nx, ny) for nx, ny in moves if board.is_valid_position((nx, ny))]
    def value():
        return 1
    def symbol(self):
        return ("\u2659",  "\u265F")[self.color == 'black']

class Board:
    """Class representing the chessboard."""
    def __init__(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]
        self._setup_board()

    def _setup_board(self):
        """Set up the chessboard with pieces in their starting positions."""
        for y in range(8):
            self.grid[1][y] = Pawn('white')
            self.grid[6][y] = Pawn('black')

        self.grid[0][0] = self.grid[0][7] = Rook('white')
        self.grid[7][0] = self.grid[7][7] = Rook('black')
        self.grid[0][1] = self.grid[0][6] = Knight('white')
        self.grid[7][1] = self.grid[7][6] = Knight('black')
        self.grid[0][2] = self.grid[0][5] = Bishop('white')
        self.grid[7][2] = self.grid[7][5] = Bishop('black')
        self.grid[0][3] = Queen('white')
        self.grid[7][3] = Queen('black')
        self.grid[0][4] = King('white')
        self.grid[7][4] = King('black')

    def is_valid_position(self, position):
        x, y = position
        return 0 <= x < 8 and 0 <= y < 8

    def move_piece(self, start, end):
        sx, sy = start
        ex, ey = end
        piece = self.grid[sx][sy]
        if piece and end in piece.valid_moves(start, self):
            self.grid[ex][ey] = piece
            self.grid[sx][sy] = None
            return True
        return False

    def display(self):
        for row in self.grid:
            print(' '.join([piece.symbol() if piece else '.' for piece in row]))
        print()
                

def play_game():
    board = Board()
    board.display()
    current_player = 'white'

    while True:
        print(f"{current_player}'s turn.")
        try:
            start = tuple(map(int, input("Enter the position of the piece to move (row col): ").split()))
            end = tuple(map(int, input("Enter the position to move to (row col): ").split()))

            if board.move_piece(start, end):
                board.display()
                current_player = 'black' if current_player == 'white' else 'white'
            else:
                print("Invalid move. Try again.")
        except (ValueError, IndexError):
            print("Invalid input. Please enter positions as two integers separated by a space (e.g., '0 1').")

# Start the game
play_game()
