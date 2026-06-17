import math 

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
    direction = -1 if color == 'W' else 1
    start_row = 6 if color == 'W' else 1
    enemy = 'B' if color == 'W' else 'W'

    if is_valid_position(row + direction, col) and board[row + direction][col] == '. ':
        moves.append(((row, col), (row + direction, col)))
        if row == start_row and board[row + 2 * direction][col] == '. ':
            moves.append(((row, col), (row + 2 * direction, col)))

    for dc in [-1, 1]:
        nr, nc = row + direction, col + dc
        if is_valid_position(nr, nc) and board[nr][nc] != '. ' and board[nr][nc][0] == enemy:
            moves.append(((row, col), (nr, nc)))
    return moves

def get_knight_moves(board, row, col):
    moves = []
    knight_moves = [(-2, -1), (-2, 1), (2, -1), (2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2)]
    color = board[row][col][0]
    for dr, dc in knight_moves:
        nr, nc = row + dr, col + dc
        if is_valid_position(nr, nc):
            target = board[nr][nc]
            if target == '. ' or target[0] != color:
                moves.append(((row, col), (nr, nc)))
    return moves

def get_rook_moves(board, row, col):
    moves = []
    color = board[row][col][0]
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        r, c = row + dr, col + dc
        while is_valid_position(r, c):
            if board[r][c] == '. ':
                moves.append(((row, col), (r, c)))
            elif board[r][c][0] != color:
                moves.append(((row, col), (r, c)))
                break
            else:
                break
            r += dr
            c += dc
    return moves

def get_bishop_moves(board, row, col):
    moves = []
    color = board[row][col][0]
    directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    for dr, dc in directions:
        r, c = row + dr, col + dc
        while is_valid_position(r, c):
            if board[r][c] == '. ':
                moves.append(((row, col), (r, c)))
            elif board[r][c][0] != color:
                moves.append(((row, col), (r, c)))
                break
            else:
                break
            r += dr
            c += dc
    return moves

def get_queen_moves(board, row, col):
    return get_rook_moves(board, row, col) + get_bishop_moves(board, row, col)

def get_king_moves(board, row, col):
    moves = []
    color = board[row][col][0]
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = row + dr, col + dc
            if is_valid_position(nr, nc):
                if board[nr][nc] == '. ' or board[nr][nc][0] != color:
                    moves.append(((row, col), (nr, nc)))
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
    (sr, sc), (er, ec) = move
    board[er][ec] = board[sr][sc]
    board[sr][sc] = '. '
    return board

def print_board(board):
    for row in board:
        print(" ".join(row))
    print()

def find_king(board, color):
    for r in range(8):
        for c in range(8):
            if board[r][c] == color + 'K':
                return (r, c)
    return None

def is_check(board, color):
    king_pos = find_king(board, color)
    if king_pos is None:
        return True
    enemy_color = 'B' if color == 'W' else 'W'
    return any(move[1] == king_pos for move in get_possible_moves(board, enemy_color))

def is_checkmate(board, color):
    if not is_check(board, color):
        return False
    for move in get_possible_moves(board, color):
        temp = [row[:] for row in board]
        make_move(temp, move)
        if not is_check(temp, color):
            return False
    return True

def is_game_over(board, suppress_output=False):
    if is_checkmate(board, 'W'):
        if not suppress_output:
            print_board(board)
            print("Checkmate! AI wins!")
        return True
    if is_checkmate(board, 'B'):
        if not suppress_output:
            print_board(board)
            print("Checkmate! You win!")
        return True
    return False

def get_player_move():
    while True:
        move = input("Enter your move (e.g., 'a7 a5'): ").strip()
        if len(move) == 5 and move[2] == ' ':
            start, end = move.split()
            sc, ec = ord(start[0]) - ord('a'), ord(end[0]) - ord('a')
            sr, er = int(start[1]) - 1, int(end[1]) - 1
            if is_valid_position(sr, sc) and is_valid_position(er, ec):
                piece = board[sr][sc]
                if piece[0] == 'W':
                    move_tuple = ((sr, sc), (er, ec))
                    if move_tuple in get_possible_moves(board, 'W'):
                        return move_tuple
                    else:
                        print("Invalid move for that piece.")
                else:
                    print("That's not your piece.")
        print("Invalid move format.")

def evaluate_board(board, color):
    score = 0
    values = {'P': 1, 'N': 3, 'B': 3, 'R': 5, 'Q': 9, 'K': 1000}
    enemy = 'W' if color == 'B' else 'B'
    for row in board:
        for piece in row:
            if piece != '. ':
                val = values[piece[1]]
                score += val if piece[0] == color else -val
    if is_check(board, enemy):
        score += 50
    if is_checkmate(board, enemy):
        score += 10000
    return score

def alpha_beta(board, depth, alpha, beta, maximizing, color):
    if depth == 0 or is_game_over(board, suppress_output=True):
        return evaluate_board(board, 'B'), None
    best_move = None
    if maximizing:
        max_eval = -math.inf
        for move in get_possible_moves(board, color):
            temp = [row[:] for row in board]
            make_move(temp, move)
            eval_score, _ = alpha_beta(temp, depth - 1, alpha, beta, False, 'W')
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
            temp = [row[:] for row in board]
            make_move(temp, move)
            eval_score, _ = alpha_beta(temp, depth - 1, alpha, beta, True, 'B')
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval, best_move

def iterative_deepening(board, max_depth, color):
    best_move = None
    for depth in range(1, max_depth + 1):
        _, best_move = alpha_beta(board, depth, -math.inf, math.inf, True, color)
    return best_move


while True:
    print_board(board)
    move = get_player_move()
    make_move(board, move)
    ai_move = iterative_deepening(board, 3, 'B')
    if ai_move:
        make_move(board, ai_move)
        print(f"AI moved from {chr(ai_move[0][1]+97)}{ai_move[0][0]+1} to {chr(ai_move[1][1]+97)}{ai_move[1][0]+1}")
    if is_game_over(board):
        break
