# Author  Ken Wheeler
# GitHub username: wheelken
# Date: 12/11/2023
# Description: Portfolio Project - This program implements a modified version of chess. The game engine is the ChessVar
# class. The pieces movement and capture mechanisms are identical to standard chess. The starting positions are also
# identical to standard chess. The winner is the first player to capture all of an opponent's pieces of one type.
# Example wins would be capturing both of the opponent's knights (two), the opponent's pawns (eight), or the
# opponent's king or queen (as there is only one). There is no checkmate, castling, en passant, or pawn promotion.
#
# The ChessVar class is supported by the classes Piece, Player, Square, and ChessBoard. The first class is the parent
# class of the requisite pieces. The ChessVar class has the private attributes self._game_state ('UNFINISHED',
# 'WHITE_WON', or 'BLACK_WON'),  two instances of the Player class representing each player ("WHITE"/"BLACK"), and an
# instance ChessBoard class; the constructor handles the initial set up of the chessboard. The methods are
# get_game_state (returns the game_state), make_move(receives the current position and the requested new position),
# translate (private helper method for translating the coordinates from algebraic notation to file/rank), print_board
# (prints the current state of the board), show_turn (prints the designated turn), and check_for winner(private helper
# method to update the game state). The Player class is the parent class for both the BLACK and WHITE players. The
# methods are starting_pieces (returns the starting pieces once the player has been initialized), make_move_and_capture,
# and all_pieces_captured(checks for end of game conditions). The class Square represents the individual squares on a
# chessboard with a color designation and the piece occupying it. The methods are get_color("WHITE"/"BLACK"),
# set_occupied(sets the Square to be occupied by a Piece object, get_occupied(returns the Piece
# object occupying the Square), and clear_occupied(sets the Square object to NONE). ChessBoard represents the actual
# chessboard with a nested dictionary of Square objects. The methods are get_board_state (provides access to the
# current state of the board to other classes), and show_board (displays the board for testing purposes). Each
# individual chess piece inherits from the parent class Piece, with the child classes specifying the behaviors for
# each type of piece. In the child classes, the movements are calculated by converting the file and rank to zero based
# indexing to calculate movements. The methods are get_name(returns the name of the chess piece), get_color (returns
# "WHITE" OR "BLACK"), get_location(returns the location), set_location( sets the location), and set_as_captured
# (designates the chess piece as being captured). These classes have been designed to support a completely
# object-oriented approach.
#
# Major Implementation changes
# -	Combing the capture and move methods to one method: make_move_and_capture(). In that same method, adding
#   in special handling for pawns which capture diagonally, and updated the first_move attribute by calling
#   a function in the Pawn class.
#
# -	Using inheritance for the White and Black Player classes
#
# - The private method translate is only used in ChessVar to translate the user input from algebraic notation
# to file then rank (ex 1A). This facilitated  easier indexing with the nested dictionaries.


class Piece:
    """Parent class representing the individual chess pieces
    Attributes: Name, location, color, and captured status

    Methods:
    get_name(): returns the name of the chess piece ("King", "Queen", "Pawn", etc.)
    get_color(): returns the color designation of the chess piece ("WHITE" OR "BLACK")
    get_location(): returns the location of the chess piece
    set_location(): sets the location of the chess piece
    set_as_captured(): designates the chest piece as being captured
    get_valid_moves(): placeholder method; the child classes will define the movement for the individual pieces
    """

    def __init__(self, name, color, location):

        self._name = name
        self._color = color
        self._location = location
        self._captured = False

    def get_name(self):
        """Returns the name for the chess piece."""

        return self._name

    def get_color(self):
        """Returns the color of the chess piece."""

        return self._color

    def get_location(self):
        """Returns the location for the chess piece in the form of file/rank."""

        return self._location

    def set_location(self, new_location):
        """Sets the new location for the chess piece."""

        self._location = new_location

    def set_as_captured(self):
        """Sets the piece to being captured."""

        self._captured = True

    def get_valid_moves(self, current_board_object):
        """The behaviors of the individual chess pieces will be defined in the child classes."""

        pass


class King(Piece):
    """Represents the King chess piece and inherits from Piece."""

    def __init__(self, color, location):
        super().__init__("King", color, location)

    def get_valid_moves(self, current_board_object):
        """Returns a list of valid moves in the format of file/then rank, the exact opposite of
        algebraic notation (chessboard coordinates), based on the current state of the board
        and chess rules: moves one square in any direction - vertically, horizontally, or
        diagonally. The parameter current_board_object is passed from the ChessBoard class to
        allow valid moves to be determined."""

        valid_moves = []
        current_file, current_rank = self._location
        file_index = int(current_file) - 1
        rank_index = ord(current_rank.upper()) - ord('A')

        directions = [
            (1, 0), (0, 1), (-1, 0), (0, -1),  # vertical and horizontal
            (1, 1), (1, -1), (-1, 1), (-1, -1)  # diagonal
        ]

        for file_offset, rank_offset in directions:
            new_file_index = file_index + file_offset
            new_rank_index = rank_index + rank_offset

            # Check if new position is inbounds
            if 0 <= new_file_index < 8 and 0 <= new_rank_index < 8:
                new_file = str(new_file_index + 1)
                new_rank = chr(new_rank_index + ord('A'))

                new_position = new_file + new_rank
                if new_file in current_board_object.get_board_state() and new_rank in \
                        current_board_object.get_board_state()[new_file]:
                    square = current_board_object.get_board_state()[new_file][new_rank]
                    # check if the square is unoccupied or occupied by an opponent's piece
                    if not square.is_occupied() or square.get_piece().get_color() != self._color:
                        valid_moves.append(new_position)

        return valid_moves


class Queen(Piece):
    """Represents the queen chess piece and inherits from Piece."""

    def __init__(self, color, location):
        super().__init__("Queen", color, location)

    def get_valid_moves(self, current_board_object):
        """Returns a list of valid moves in the format of file/then rank, the exact opposite of
        algebraic notation (chess board coordinates), based on the current state of the board
        and chess rules. The queen combines the powers of the rook and bishop, moving any number of
        squares vertically, horizontally, or diagonally. The parameter current_board_object is passed
        from the ChessBoard class to allow valid moves to be determined."""

        valid_moves = []
        current_file, current_rank = self._location
        file_index = int(current_file) - 1
        rank_index = ord(current_rank.upper()) - ord('A')

        directions = [
            (1, 0), (0, 1), (-1, 0), (0, -1),  # vertical and horizontal
            (1, 1), (1, -1), (-1, 1), (-1, -1)  # diagonal
        ]

        for file_offset, rank_offset in directions:
            for i in range(1, 8):
                new_file_index = file_index + file_offset * i
                new_rank_index = rank_index + rank_offset * i

                # check if new position is inbounds
                if 0 <= new_file_index < 8 and 0 <= new_rank_index < 8:
                    new_file = str(new_file_index + 1)
                    new_rank = chr(new_rank_index + ord('A'))

                    new_position = new_file + new_rank
                    if new_file in current_board_object.get_board_state() and new_rank in \
                            current_board_object.get_board_state()[new_file]:
                        square = current_board_object.get_board_state()[new_file][new_rank]
                        # check if the square is unoccupied or occupied by an opponent's piece
                        if not square.is_occupied() or square.get_piece().get_color() != self._color:
                            valid_moves.append(new_position)
                        if square.is_occupied():
                            break

        return valid_moves


class Bishop(Piece):
    """Represents the bishop chess piece and inherits from Piece."""

    def __init__(self, color, location):
        super().__init__("Bishop", color, location)

    def get_valid_moves(self, current_board_object):
        """Returns a list of valid moves in the format of file then rank, the exact opposite of
        algebraic notation (chess board coordinates), based on the current state of the board
        and chess rules moves diagonally any number of squares, must always stay on squares of the same color,
        and cannot jump over other pieces. The parameter current_board is passed from the ChessBoard class to
        allow valid moves to be determined."""

        valid_moves = []
        current_file, current_rank = self._location
        file_index = int(current_file) - 1
        rank_index = ord(current_rank.upper()) - ord('A')

        # directions for diagonal movement: up-right, up-left, down-right, down-left
        diagonal_offsets = [
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]

        for file_offset, rank_offset in diagonal_offsets:
            for i in range(1, 8):  # check each diagonal direction
                new_file_index = file_index + file_offset * i
                new_rank_index = rank_index + rank_offset * i

                # check for inbounds
                if 0 <= new_file_index < 8 and 0 <= new_rank_index < 8:
                    new_file = str(new_file_index + 1)
                    new_rank = chr(new_rank_index + ord('A'))

                    new_position = new_file + new_rank
                    if new_file in current_board_object.get_board_state() and new_rank in \
                            current_board_object.get_board_state()[new_file]:
                        square = current_board_object.get_board_state()[new_file][new_rank]
                        # check if the square is unoccupied or occupied by an opponent's piece
                        if not square.is_occupied() or square.get_piece().get_color() != self._color:
                            valid_moves.append(new_position)
                        if square.is_occupied():
                            break  # stop checking in this direction at an occupied square

        return valid_moves


class Knight(Piece):
    """Represents the knight chess piece and inherits from Piece."""

    def __init__(self, color, location):
        super().__init__("Knight", color, location)

    def get_valid_moves(self, current_board_object):
        """Returns a list of valid moves in the format of file/then rank, the exact opposite of
        algebraic notation (chess board coordinates), based on the current state of the board
        and chess rules: moves in an L-shape: two squares in one direction (horizontal or vertical)
        and then one square perpendicular to that direction, or vice versa. Knights
        can jump over other pieces. The parameter current_board is passed from the
        ChessBoard class to allow valid moves to be determined."""

        valid_moves = []
        current_file, current_rank = self._location
        file_index = int(current_file) - 1
        rank_index = ord(current_rank.upper()) - ord('A')
        # valid moves based off rank and file changes
        move_offsets = [
            (2, 1), (1, 2), (-2, 1), (-1, 2),
            (2, -1), (1, -2), (-2, -1), (-1, -2)
        ]

        for file_offset, rank_offset in move_offsets:
            new_file_index = file_index + file_offset
            new_rank_index = rank_index + rank_offset

            # check for inbounds
            if 0 <= new_file_index < 8 and 0 <= new_rank_index < 8:
                new_file = str(new_file_index + 1)
                new_rank = chr(new_rank_index + ord('A'))

                new_position = new_file + new_rank

                # check if the Square is valid
                if new_file in current_board_object.get_board_state() and new_rank in \
                        current_board_object.get_board_state()[new_file]:
                    square = current_board_object.get_board_state()[new_file][new_rank]
                    # check if the square is empty or occupied by an opponent's piece
                    if not square.is_occupied() or square.get_piece().get_color() != self._color:
                        valid_moves.append(new_position)
        return valid_moves


class Rook(Piece):
    """Represents the rook chess piece and inherits from Piece."""

    def __init__(self, color, location):
        super().__init__("Rook", color, location)

    def get_valid_moves(self, current_board_object):
        """Returns a list of valid moves in the format of file/then rank, the exact opposite of
        algebraic notation (chess board coordinates), based on the current state of the board
        and chess rules: moves any number of squares vertically or horizontally, but not diagonally.
        The parameter current_board is passed from the ChessBoard class to allow valid
        moves to be determined."""

        valid_moves = []
        current_file, current_rank = self._location
        file_index = int(current_file) - 1
        rank_index = ord(current_rank.upper()) - ord('A')

        # check for horizontal moves
        for rank_offset in [-1, 1]:  # left (-1) and right (+1)
            for i in range(1, 8):
                new_rank_index = rank_index + rank_offset * i
                if 0 <= new_rank_index < 8:
                    new_rank = chr(new_rank_index + ord('A'))
                    new_position = current_file + new_rank
                    square = current_board_object.get_board_state()[current_file][new_rank]
                    if not square.is_occupied() or square.get_piece().get_color() != self._color:
                        valid_moves.append(new_position)
                    if square.is_occupied():
                        break

        # check vertical moves
        for file_offset in [-1, 1]:  # up (-1) and down (+1)
            for i in range(1, 8):
                new_file_index = file_index + file_offset * i
                if 0 <= new_file_index < 8:
                    new_file = str(new_file_index + 1)
                    new_position = new_file + current_rank
                    square = current_board_object.get_board_state()[new_file][current_rank]
                    if not square.is_occupied() or square.get_piece().get_color() != self._color:
                        valid_moves.append(new_position)
                    if square.is_occupied():
                        break
        return valid_moves


class Pawn(Piece):
    """Represents a pawn chess piece and inherits from Piece."""

    def __init__(self, color, location):
        super().__init__("Pawn", color, location)

        # this will be updated to False after the first move
        self._first_move = True

    def update_first_move(self):
        """Updates the first_move indicator once a move has been made. This function will be called
        in the player class by make_move_and_capture. This will ensure the first_move indicator is called
        only after a move has been made."""

        if self._first_move is True:
            # update the first_move indicator
            self._first_move = False

    def get_valid_moves(self, current_board_object):
        """Returns a list of valid moves in the format of file then rank, the exact opposite of
        algebraic notation (chess board coordinates), based on the current state of the board
        and chess rules: moves forward one square, but captures diagonally. On its first move, it
        can move forward two squares. The parameter current_board_object is passed from the ChessBoard
        class to allow valid moves to be determined."""

        valid_moves = []
        file, rank = self._location

        direction = 1 if self._color == "WHITE" else -1
        current_board_state = current_board_object.get_board_state()

        # forward move
        next_file = str(int(file) + direction)
        if 1 <= int(next_file) <= 8:
            if current_board_state[next_file][rank].get_piece() is None:
                valid_moves.append(next_file + rank)

                # check two squares forward on first move
                if self._first_move:
                    next_next_file = str(int(file) + 2 * direction)
                    if current_board_state[next_next_file][rank].get_piece() is None:
                        valid_moves.append(next_next_file + rank)

        # diagonal captures
        for diagonal in [-1, 1]:  # check left and right
            new_rank = chr(ord(rank) + diagonal)
            if 'A' <= new_rank <= 'H':
                diag_file = str(int(file) + direction)
                if (current_board_state[diag_file][new_rank].get_piece() and
                        current_board_state[diag_file][new_rank].get_piece().get_color() != self._color):
                    valid_moves.append(diag_file + new_rank)

        return valid_moves


class Player:
    """The parent class representing a player in the ChessVar game. The color is designated by the
    ChessVar class as "WHITE" or "BLACK" with the starting pieces represented by a nested
    dictionary; a second dictionary stores the captured pieces. Each player is initiated with their
    assigned color.

    Methods:
    starting_pieces()- Returns the starting pieces once the player has been initialized.

    make_move_and_capture(): Receives the previous position, the requested new position, and the
    current state of the chess board from ChessVar, will make the requested move, and return
    True if the move is valid. If the move is not valid, it will return False.

    all_pieces_captured() - checks for end of game conditions; once all pieces of a specific type
    have been captured, the game is over.
    """

    def __init__(self, player_color):
        self._color = player_color
        # represents the starting pieces
        self._starting_pieces = {}
        # represents the captured pieces
        self._captured_pieces = {}

    def starting_pieces(self):
        """Returns the starting pieces once the player has been initialized."""

        return self._starting_pieces

    def make_move_and_capture(self, current_position, new_position, chess_board_object):
        """Receives the position of the piece to be moved and the requested new position; it will
        return True if successful, false if otherwise. """

        # file and rank from the positions provided by ChessVar
        current_file, current_rank = current_position
        new_file, new_rank = new_position
        # get the moving piece from the current position
        moving_piece = chess_board_object.get_board_state()[current_file][current_rank].get_piece()

        # 1st check for valid move - if the Square is empty or belongs to the opposing player
        if moving_piece is None or moving_piece.get_color() != self._color:
            return False

        # if the requested position is not a valid move
        if new_position not in moving_piece.get_valid_moves(chess_board_object):
            return False

        # make the move
        target_square = chess_board_object.get_board_state()[new_file][new_rank]
        if target_square.is_occupied():
            # if occupied by an opposing piece
            if target_square.get_piece().get_color() != self._color:

                # special case handling for Pawns
                if moving_piece.get_name() == "Pawn" and new_rank != current_rank:
                    moving_piece.update_first_move()
                    captured_piece_type = target_square.get_piece().get_name()
                    # add to dictionary of captured pieces
                    self._captured_pieces[captured_piece_type] = self._captured_pieces.get(captured_piece_type, 0) + 1
                    target_square.get_piece().set_as_captured()

                    # set the chessboard's Square object to reference the moving piece
                    chess_board_object.get_board_state()[new_file][new_rank].set_piece(moving_piece)
                    # set the previous position of the moving piece to None
                    chess_board_object.get_board_state()[current_file][current_rank].clear_piece()
                    # change the location of the moving piece to reference its new location on the board
                    moving_piece.set_location(new_position)
                    return True

                captured_piece_type = target_square.get_piece().get_name()
                # add to dictionary of captured pieces
                self._captured_pieces[captured_piece_type] = self._captured_pieces.get(captured_piece_type, 0) + 1
                target_square.get_piece().set_as_captured()

        # set the chessboard's Square object to reference the moving piece
        chess_board_object.get_board_state()[new_file][new_rank].set_piece(moving_piece)
        # set the previous position of the moving piece to None
        chess_board_object.get_board_state()[current_file][current_rank].clear_piece()
        # change the location of the moving piece to reference its new location on the board
        moving_piece.set_location(new_position)
        if moving_piece.get_name() == "Pawn":
            moving_piece.update_first_move()
        return True

    def all_pieces_captured(self):
        """ Returns true if all the pieces of one type have been captured-end game condition"""

        total_pieces = {
            'King': 1,
            'Queen': 1,
            'Bishop': 2,
            'Knight': 2,
            'Rook': 2,
            'Pawn': 8
        }

        for piece_type, total_count in total_pieces.items():
            if self._captured_pieces.get(piece_type, 0) == total_count:
                return True

        return False


class BlackPlayer(Player):
    """Inherits from the Player class. This child class represents the player with the Black
    pieces. The Class initializes the board by assigning chest pieces their proper positions.

    Methods:
    set_board()- initializes the board with the starting pieces in the identical positions to
    standard chess with their appropriate color designations.
    """

    def __init__(self, player_color):
        super().__init__("BLACK")

        self._color = player_color

    def set_board(self):
        """Initializes the board for the Player controlling the BLACK pieces."""

        self._starting_pieces = {
            '1': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '2': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '3': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '4': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '5': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '6': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '7': {"A": Pawn("BLACK", "7A"), "B": Pawn("BLACK", "7B"),
                  "C": Pawn("BLACK", "7C"), "D": Pawn("BLACK", "7D"),
                  "E": Pawn("BLACK", "7E"), "F": Pawn("BLACK", "7F"),
                  "G": Pawn("BLACK", "7G"), "H": Pawn("BLACK", "7H")},

            '8': {"A": Rook("BLACK", "8A"), "B": Knight("BLACK", "8B"),
                  "C": Bishop("BLACK", "8C"), "D": Queen("BLACK", "8D"),
                  "E": King("BLACK", "8E"), "F": Bishop("BLACK", "8F"),
                  "G": Knight("BLACK", "8G"), "H": Rook("BLACK", "8H")}
        }


class WhitePlayer(Player):
    """Inherits from the Player class. This child class represents the player with the WHITE
    pieces. The Class initializes the board by assigning chest pieces their proper positions.

    Methods:
    set_board()- initializes the board with the starting pieces in the identical positions to
    standard chess with their appropriate color designations.
    """

    def __init__(self, player_color):
        super().__init__("WHITE")

        self._color = player_color

    def set_board(self):
        """Initializes the board for the Player controlling the WHITE PIECES."""

        # starting positions for WHITE

        self._starting_pieces = {
            '1': {"A": Rook("WHITE", "1A"), "B": Knight("WHITE", "1B"),
                  "C": Bishop("WHITE", "1C"), "D": Queen("WHITE", "1D"),
                  "E": King("WHITE", "1E"), "F": Bishop("WHITE", "1F"),
                  "G": Knight("WHITE", "1G"), "H": Rook("WHITE", "1H")},

            '2': {"A": Pawn("WHITE", "2A"), "B": Pawn("WHITE", "2B"),
                  "C": Pawn("WHITE", "2C"), "D": Pawn("WHITE", "2D"),
                  "E": Pawn("WHITE", "2E"), "F": Pawn("WHITE", "2F"),
                  "G": Pawn("WHITE", "2G"), "H": Pawn("WHITE", "2H")},

            '3': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '4': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '5': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '6': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '7': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None},

            '8': {"A": None, "B": None, "C": None, "D": None, "E": None, "F": None, "G": None, "H": None}
                }


class Square:
    """Represents the individual squares on a chess board with a color designation and
    the chess piece occupying it

    Methods:
    get_color(): WHITE or BLACK
    set_occupied(): sets the Square to be occupied by a Piece object
    get_occupied(): returns the Piece object occupying the Square
    clear_occupied(): sets the Square object to NONE
    """

    def __init__(self, assigned_color):

        # since the color won't change, the constructor can designate it
        self._color = assigned_color
        self._occupied = None

    def get_color(self):
        """Returns the color designation of the square"""

        return self._color

    def get_piece(self):
        """Returns the piece object occupying the Square."""

        return self._occupied

    def set_piece(self, chess_piece_object):
        """Receives the piece to occupy the square."""

        self._occupied = chess_piece_object

    def clear_piece(self):
        """Used to designate the piece as being unoccupied by setting the
        private corresponding data member to None. no return value, but this may
        be changed to True if successful."""

        self._occupied = None

    def is_occupied(self):
        """Returns True if the space is occupied, false otherwise."""

        return self._occupied is not None


class ChessBoard:
    """This class uses a nested dictionary of Square objects to represent the chess board. The
    initial chess board set up is handled by the Player class.

    Methods:
        setup_board(): Iterates over the nested dictionaries setting each Square object to reference the appropriate
        starting piece(identical to standard chess).

        get_board_state(): Provides access to the current state of the board.

        show_board(): Displays the board for testing purposes, showing the
        pieces and square colors.
    """

    def __init__(self):

        self._board = {
            '1': {"A": Square("BLACK"), "B": Square("WHITE"), "C": Square("BLACK"), "D": Square("WHITE"),
                  "E": Square("BLACK"), "F": Square("WHITE"), "G": Square("BLACK"), "H": Square("WHITE")},

            '2': {"A": Square("WHITE"), "B": Square("BLACK"), "C": Square("WHITE"), "D": Square("BLACK"),
                  "E": Square("WHITE"), "F": Square("BLACK"), "G": Square("WHITE"), "H": Square("BLACK")},

            '3': {"A": Square("BLACK"), "B": Square("WHITE"), "C": Square("BLACK"), "D": Square("WHITE"),
                  "E": Square("BLACK"), "F": Square("WHITE"), "G": Square("BLACK"), "H": Square("WHITE")},

            '4': {"A": Square("WHITE"), "B": Square("BLACK"), "C": Square("WHITE"), "D": Square("BLACK"),
                  "E": Square("WHITE"), "F": Square("BLACK"), "G": Square("WHITE"), "H": Square("BLACK")},

            '5': {"A": Square("BLACK"), "B": Square("WHITE"), "C": Square("BLACK"), "D": Square("WHITE"),
                  "E": Square("BLACK"), "F": Square("WHITE"), "G": Square("BLACK"), "H": Square("WHITE")},

            '6': {"A": Square("WHITE"), "B": Square("BLACK"), "C": Square("WHITE"), "D": Square("BLACK"),
                  "E": Square("WHITE"), "F": Square("BLACK"), "G": Square("WHITE"), "H": Square("BLACK")},

            '7': {"A": Square("BLACK"), "B": Square("WHITE"), "C": Square("BLACK"), "D": Square("WHITE"),
                  "E": Square("BLACK"), "F": Square("WHITE"), "G": Square("BLACK"), "H": Square("WHITE")},

            '8': {"A": Square("WHITE"), "B": Square("BLACK"), "C": Square("WHITE"), "D": Square("BLACK"),
                  "E": Square("WHITE"), "F": Square("BLACK"), "G": Square("WHITE"), "H": Square("BLACK")}
        }

    def setup_board(self, starting_pieces):
        """Sets each Square object to reference the appropriate piece. The starting positions are identical to standard
        chess. """

        for file in starting_pieces:
            for rank in starting_pieces[file]:
                piece = starting_pieces[file][rank]
                if piece:
                    self._board[file][rank].set_piece(piece)

    def get_board_state(self):
        """Returns the current state of the ChessBoard. This will make the current state of the board accessible to
        other classes."""

        return self._board

    def show_board(self):
        """Used to display the board primarily for testing purposes."""

        print("     A         B         C        D          E         F         G         H")
        for file in self._board:
            row_display = file + " "
            for rank in self._board[file]:
                square = self._board[file][rank]
                if square.is_occupied():
                    piece = square.get_piece()
                    piece_display = f"{piece.get_color()} {piece.get_name()[0]}"
                else:
                    piece_display = "....."
                row_display += f"{piece_display:10}"
            print(row_display)


class ChessVar:
    """The players are designated as "BLACK" and "WHITE" with the turns being
    tracked as 1 and O respectively (White moving first)."""

    def __init__(self):

        # starting point is 'UNFINISHED'
        self._game_state = 'UNFINISHED'
        self._black_player = BlackPlayer("BLACK")  # 1 BLACK moves second
        self._white_player = WhitePlayer("WHITE")  # 0 WHITE moves first
        self._board = ChessBoard()
        self._black_player.set_board()
        self._white_player.set_board()
        self._board.setup_board(self._black_player.starting_pieces())
        self._board.setup_board(self._white_player.starting_pieces())
        # White moves first
        self._turn = 0

    def get_game_state(self):
        """ Returns the game_state as 'UNFINISHED','WHITE_WON', or 'BLACK_WON'. """

        return self._game_state

    def _translate(self, square_position):
        """Receives a string designating a square on the chessboard, in algebraic notation,
        and translates it to a tuple of strings that is used to index the nested dictionary
        implementation representing the chessboard."""

        file, rank = square_position
        new_square_position = rank + file.upper()
        return str(new_square_position)

    def make_move(self, move_from, move_to):
        """Receives 2 strings that represent the square moved from and the square
        moved to (example 'b3', 'c4'). If the square being moved from does not
        contain a piece belonging to the player whose turn it is, or if the
        indicated move is not legal, or if the game has already been won, then
        returns False. These 3 conditions will be checked first. Otherwise, it will make
        the indicated move, remove any captured piece, update the game state (if necessary),
        update the turn, and return True."""

        if self._game_state != 'UNFINISHED':
            return False

        # translate the pieces into the format of file/rank to index the nested dictionaries
        translated_from = self._translate(move_from)
        translated_to = self._translate(move_to)
        if self._turn == 0:
            successful_move = self._white_player.make_move_and_capture(translated_from, translated_to, self._board)
        else:
            successful_move = self._black_player.make_move_and_capture(translated_from, translated_to, self._board)

        if successful_move:
            if self._check_for_winner():
                # if there is a winner, _check_for_winner() will update the game_state
                return True

            # change the turn
            self._turn = 1 - self._turn
            return True
        else:
            return False

    def _check_for_winner(self):
        """This private method will be called at the end of each turn. If a winner has
        been determined, the game_state is changed to designate the winner,
        and returns True."""

        if self._black_player.all_pieces_captured() is True:
            self._game_state = 'BLACK_WON'
            return True

        if self._white_player.all_pieces_captured() is True:
            self._game_state = 'WHITE_WON'
            return True

        return False

    def print_board(self):
        """Prints the board primarily for debugging purposes by calling
        show_board() from the ChessBoard class"""

        self._board.show_board()

    def show_turn(self):
        """Shows if the turn is "WHITE" or "BLACK", primarily used for debugging."""

        if self._turn == 0:
            print("WHITE TURN")
        else:
            print("BLACK TURN")
