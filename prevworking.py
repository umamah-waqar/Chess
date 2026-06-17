#WORKING CODE WITHHH CORRECT AI ALGOS AND CHECKMATE PART AS WELL.
#The problem is with 
import math

# Chess board initialization
board = [
    ['BR', 'BN', 'BB', 'BQ', 'BK', 'BB', 'BN', 'BR'],
    ['BP', 'BP', 'BP', 'BP', 'BP', 'BP', 'BP', 'BP'],
    ['. ', '. ', '. ', '. ', '. ', '. ', '. ', '. '],
    ['. ', '. ', '. ', '. ', '. ', '. ', '. ', '. '],
    ['. ', '. ', '. ', '. ', '. ', '. ', '. ', '. '],
    ['. ', '. ', '. ', '. ', '. ', '. ', '. ', '. '],
    ['WP', 'WP', 'WP', 'WP', 'WP', 'WP', 'WP', 'WP'],
    ['WR', 'WN', 'WB', 'WQ', 'WK', 'WB', 'WN', 'WR'],
]

def is_valid_position(row, col):
    return 0 <= row < 8 and 0 <= col < 8

def get_pawn_moves(board, row, col, color):
    moves = []
    direction = -1 if color == 'W' else 1  # White moves up (-1), Black moves down (+1)

    # Single step forward
    if is_valid_position(row + direction, col) and board[row + direction][col] == '. ':
        moves.append(((row, col), (row + direction, col)))

    # Double step from the starting position
    if (row == 6 and color == 'W' or row == 1 and color == 'B') and board[row + 2 * direction][col] == '. ':
        moves.append(((row, col), (row + 2 * direction, col)))

    # Diagonal captures
    for dc in [-1, 1]:
        if is_valid_position(row + direction, col + dc):
            target_piece = board[row + direction][col + dc]
            if target_piece != '. ' and target_piece[0] != color:  
                moves.append(((row, col), (row + direction, col + dc)))

    return moves

def get_knight_moves(board, row, col):
    moves = []
    knight_moves = [(-2, -1), (-2, 1), (2, -1), (2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2)]
    for dr, dc in knight_moves:
        new_row, new_col = row + dr, col + dc
        if is_valid_position(new_row, new_col):
            if board[new_row][new_col] == '. ' or board[new_row][new_col][0] != board[row][col][0]:
                moves.append(((row, col), (new_row, new_col)))
    return moves

def get_rook_moves(board, row, col):
    moves = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
    for dr, dc in directions:
        r, c = row, col
        while is_valid_position(r + dr, c + dc):
            r, c = r + dr, c + dc
            if board[r][c] == '. ':
                moves.append(((row, col), (r, c)))
            else:
                if board[r][c][0] != board[row][col][0]:  
                    moves.append(((row, col), (r, c)))
                break
    return moves

def get_bishop_moves(board, row, col):
    moves = []
    directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    for dr, dc in directions:
        r, c = row, col
        while is_valid_position(r + dr, c + dc):
            r, c = r + dr, c + dc
            if board[r][c] == '. ':
                moves.append(((row, col), (r, c)))
            else:
                if board[r][c][0] != board[row][col][0]:  
                    moves.append(((row, col), (r, c)))
                break
    return moves

def get_queen_moves(board, row, col):
    return get_rook_moves(board, row, col) + get_bishop_moves(board, row, col)

def get_king_moves(board, row, col):
    moves = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            new_row, new_col = row + dr, col + dc
            if is_valid_position(new_row, new_col):
                if board[new_row][new_col] == '. ' or board[new_row][new_col][0] != board[row][col][0]:
                    moves.append(((row, col), (new_row, new_col)))
    return moves

def get_possible_moves(board, color):
    all_moves = []
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if piece != '. ' and piece[0] == color:
                if piece[1] == 'P':
                    all_moves += get_pawn_moves(board, row, col, color)
                elif piece[1] == 'N':
                    all_moves += get_knight_moves(board, row, col)
                elif piece[1] == 'R':
                    all_moves += get_rook_moves(board, row, col)
                elif piece[1] == 'B':
                    all_moves += get_bishop_moves(board, row, col)
                elif piece[1] == 'Q':
                    all_moves += get_queen_moves(board, row, col)
                elif piece[1] == 'K':
                    all_moves += get_king_moves(board, row, col)
    return all_moves

def make_move(board, move):
    (start_row, start_col), (end_row, end_col) = move
    board[end_row][end_col] = board[start_row][start_col]
    board[start_row][start_col] = '. '
    return board

def print_board(board):
    for row in board:
        print(" ".join(row))
    print("\n")

def find_king(board, color):
    for row in range(8):
        for col in range(8):
            if board[row][col] == color + 'K':
                return row, col
    return None

def is_game_over(board):
    if is_checkmate(board, 'W'):
        print("Checkmate! AI wins!")
        return True
    if is_checkmate(board, 'B'):
        print("Checkmate! You win!")
        return True
    return False

def is_checkmate(board, color):
    king_pos = find_king(board, color)
    if not king_pos:
        return False  # King is somehow missing, game should be over

    opponent_color = 'B' if color == 'W' else 'W'
    
    # Check if the king is in check
    is_in_check = any(move[1] == king_pos for move in get_possible_moves(board, opponent_color))
    if not is_in_check:
        return False  # If king is not in check, it's not checkmate

    # Check if there are any valid moves to get out of check
    for move in get_possible_moves(board, color):
        new_board = [row[:] for row in board]  # Deep copy
        make_move(new_board, move)
        new_king_pos = find_king(new_board, color)  # Find new king position after move
        if not any(move[1] == new_king_pos for move in get_possible_moves(new_board, opponent_color)):
            return False  # If king can escape check, it's not checkmate

    return True  # No valid escape moves => Checkmate

def is_game_over(board):
    if is_checkmate(board, 'W'):
        print("Checkmate! AI wins!")
        return True
    if is_checkmate(board, 'B'):
        print("Checkmate! You win!")
        return True
    return False

def get_player_move():
    while True:
        move = input("Enter your move (e.g., 'c2 c4'): ").strip()
        if len(move) == 5 and move[2] == ' ':
            start, end = move.split()
            start_col, end_col = ord(start[0]) - ord('a'), ord(end[0]) - ord('a')
            start_row, end_row = int(start[1]) - 1, int(end[1]) - 1  # Updated row indexing

            if is_valid_position(start_row, start_col) and is_valid_position(end_row, end_col):
                if board[start_row][start_col][0] == 'W':  # Ensure player moves White pieces
                    return (start_row, start_col), (end_row, end_col)
                else:
                    print("Invalid move. You can only move White pieces.")
            else:
                print("Invalid move, try again.")
        else:
            print("Invalid input format, use 'c2 c4' format.")


def alpha_beta(board, depth, alpha, beta, maximizing_player, color):
    if depth == 0 or is_game_over(board):
        return evaluate_board(board, color), None  # Ensure only the evaluation score is returned
    
    best_move = None
    if maximizing_player:
        max_eval = -math.inf
        for move in get_possible_moves(board, color):
            new_board = [row[:] for row in board]  # Deep copy of the board
            make_move(new_board, move)
            eval_score, _ = alpha_beta(new_board, depth - 1, alpha, beta, False, 'B' if color == 'W' else 'W')
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = math.inf
        for move in get_possible_moves(board, color):
            new_board = [row[:] for row in board]  # Deep copy of the board
            make_move(new_board, move)
            eval_score, _ = alpha_beta(new_board, depth - 1, alpha, beta, True, 'B' if color == 'W' else 'W')
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval, best_move


def evaluate_board(board, color):
    # Simple evaluation function (this could be enhanced)
    score = 0
    for row in board:
        for piece in row:
            if piece != '. ':
                piece_value = {'P': 1, 'N': 3, 'B': 3, 'R': 5, 'Q': 9, 'K': 1000}
                piece_color = piece[0]
                value = piece_value.get(piece[1], 0)
                if piece_color == color:
                    score += value
                else:
                    score -= value
    return score

def iterative_deepening(board, max_depth, color):
    best_move = None
    for depth in range(1, max_depth + 1):
        _, best_move = alpha_beta(board, depth, -math.inf, math.inf, True, color)
    return best_move

# Main loop
while True:
    print_board(board)
    player_move = get_player_move()
    board = make_move(board, player_move)

    if is_game_over(board):
        print("Game over! You win!")
        exit()

    ai_move = iterative_deepening(board, 2, 'B')  # AI selects a move for Black
    if ai_move:
        board = make_move(board, ai_move)
        print(f"AI moved from {chr(ai_move[0][1] + ord('a'))}{ai_move[0][0] + 1} to {chr(ai_move[1][1] + ord('a'))}{ai_move[1][0] + 1}")

    if is_game_over(board):
        print("Game over! AI wins!")
        exit()

