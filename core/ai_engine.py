import time
import math
from core.constants import *

class AIPlayer:
    """AI Player sử dụng Minimax + Alpha-Beta Pruning cho trò chơi Caro"""
    
    def __init__(self, player_id):
        self.player_id = player_id
        self.opponent_id = PLAYER_X if player_id == PLAYER_O else PLAYER_O
        self.nodes_visited = 0
        self.tt = {}  # Transposition Table (bộ nhớ đệm)

    def count_line(self, r, c, dr, dc, player):
        """
        Đếm số quân liên tiếp và tính trạng thái (bị chặn hay mở).
        Trả về: (số quân liên tiếp, bị chặn bên trái, bị chặn bên phải)
        """
        count = 1
        
        # Đếm theo hướng thuận (dx, dy)
        nr, nc = r + dr, c + dc
        left_blocked = False
        while 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE and self.board[nr][nc] == player:
            count += 1
            nr += dr
            nc += dc
        # Kiểm tra ô tiếp theo có bị chặn không
        if not (0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE):
            left_blocked = True
        elif self.board[nr][nc] != EMPTY:
            left_blocked = True
            
        # Đếm theo hướng ngược (-dx, -dy)
        nr, nc = r - dr, c - dc
        right_blocked = False
        count_reverse = 0
        while 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE and self.board[nr][nc] == player:
            count_reverse += 1
            nr -= dr
            nc -= dc
        count += count_reverse
        
        # Kiểm tra ô tiếp theo có bị chặn không
        if not (0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE):
            right_blocked = True
        elif self.board[nr][nc] != EMPTY:
            right_blocked = True
            
        return count, left_blocked, right_blocked

    def evaluate_position(self, board, r, c, player):
        """
        Lượng giá điểm cho một nước đi cụ thể (r, c) từ góc độ người chơi.
        Sử dụng heuristic Gomoku chuẩn.
        """
        # Đặt quân tạm thời
        board[r][c] = player
        score = 0
        
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]  # Ngang, Dọc, Chéo xuôi, Chéo ngược
        
        for dr, dc in directions:
            count, left_blocked, right_blocked = self.count_line(r, c, dr, dc, player)
            
            # 5 quân liên tiếp → Thắng tuyệt đối
            if count >= 5:
                board[r][c] = EMPTY
                return SCORES['WIN_5']
            
            # 4 quân hở cả 2 đầu → Cực kỳ mạnh
            if count == 4 and not left_blocked and not right_blocked:
                score += SCORES['ALIVE_4']
            # 4 quân bị chặn 1 đầu → Rất mạnh
            elif count == 4:
                score += SCORES['BLOCKED_4']
            
            # 3 quân hở cả 2 đầu → Tiềm năng cao (tạo bẫy 3-3)
            if count == 3 and not left_blocked and not right_blocked:
                score += SCORES['ALIVE_3']
            # 3 quân bị chặn 1 đầu → Bình thường
            elif count == 3:
                score += SCORES['BLOCKED_3']
            
            # 2 quân hở cả 2 đầu → Tiềm năng
            if count == 2 and not left_blocked and not right_blocked:
                score += SCORES['ALIVE_2']
            # 2 quân bị chặn 1 đầu → Yếu
            elif count == 2:
                score += SCORES['BLOCKED_2']
        
        # Bỏ quân tạm thời
        board[r][c] = EMPTY
        
        return score

    def evaluate_board(self, board):
        """
        Lượng giá toàn bộ bàn cờ.
        Tính tổng điểm tấn công (AI) - tổng điểm phòng ngự (Đối thủ).
        """
        # Lưu trữ board để dùng trong count_line
        self.board = board
        
        score = 0
        empty_cells = []
        
        # Tìm tất cả ô trống và tính điểm
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if board[r][c] == EMPTY:
                    empty_cells.append((r, c))
        
        # Tính điểm cho nước đi của AI (Tấn công)
        for r, c in empty_cells:
            my_score = self.evaluate_position(board, r, c, self.player_id)
            score += my_score
        
        # Tính điểm cho nước đi của đối thủ (Phòng ngự)
        for r, c in empty_cells:
            opp_score = self.evaluate_position(board, r, c, self.opponent_id)
            # Phòng ngự quan trọng hơn tấn công lên tới 50%
            score -= int(opp_score * 1.2)
        
        return score

    def move_ordering(self, moves, board):
        """
        Sắp xếp nước đi ưu tiên.
        Nước đi hay nhất sẽ được duyệt trước → Alpha-Beta hiệu quả hơn.
        """
        # Lưu board tạm
        self.board = board
        
        move_scores = []
        for r, c in moves:
            # Lượng giá nước đi này
            my_eval = self.evaluate_position(board, r, c, self.player_id)
            opp_eval = self.evaluate_position(board, r, c, self.opponent_id)
            
            # Score = tấn công - phòng ngự
            total_score = my_eval - int(opp_eval * 0.9)
            move_scores.append(((r, c), total_score))
        
        # Sắp xếp giảm dần theo điểm
        move_scores.sort(key=lambda x: x[1], reverse=True)
        return [m[0] for m in move_scores]

    def minimax(self, game, depth, alpha, beta, maximizing_player):
        """
        Thuật toán Minimax với Alpha-Beta Pruning.
        
        Args:
            game: Đối tượng CaroGame
            depth: Độ sâu hiện tại
            alpha: Giá trị Alpha (tối đa)
            beta: Giá trị Beta (tối thiểu)  
            maximizing_player: True nếu lượt của AI, False nếu lượt đối thủ
        
        Returns:
            (evaluation_score, best_move)
        """
        self.nodes_visited += 1
        
        # Kiểm tra trạng thái kết thúc
        potential_moves = game.get_potential_moves()
        
        if depth == 0 or not potential_moves:
            return self.evaluate_board(game.board), None

        # Sắp xếp nước đi để tối ưu cắt tỉa
        ordered_moves = self.move_ordering(potential_moves, game.board)
        best_move = None

        if maximizing_player:
            # Đây là lượt của AI (muốn maximize điểm)
            max_eval = -math.inf
            for move in ordered_moves:
                r, c = move
                game.make_move(r, c, self.player_id)
                eval_score, _ = self.minimax(game, depth - 1, alpha, beta, False)
                game.undo_move()
                
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = move
                
                alpha = max(alpha, eval_score)
                if beta <= alpha:  # Cắt tỉa nhánh Beta
                    break
            
            return max_eval, best_move
        else:
            # Đây là lượt của đối thủ (muốn minimize điểm AI)
            min_eval = math.inf
            for move in ordered_moves:
                r, c = move
                game.make_move(r, c, self.opponent_id)
                eval_score, _ = self.minimax(game, depth - 1, alpha, beta, True)
                game.undo_move()
                
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = move
                
                beta = min(beta, eval_score)
                if beta <= alpha:  # Cắt tỉa nhánh Alpha
                    break
            
            return min_eval, best_move

    def get_best_move_iterative(self, game, max_depth=3, time_limit=2.0):
        """
        Tìm nước đi tốt nhất bằng Iterative Deepening.
        Tìm sâu dần (depth 1, 2, 3...) cho đến khi hết thời gian hoặc đạt độ sâu tối đa.
        
        Returns:
            (best_move, evaluation, execution_time_ms, nodes_searched)
        """
        start_time = time.time()
        best_move = None
        current_eval = 0
        self.nodes_visited = 0

        for depth in range(1, max_depth + 1):
            eval_score, move = self.minimax(game, depth, -math.inf, math.inf, True)
            
            if move:
                best_move = move
                current_eval = eval_score
            
            # Nếu tìm thấy nước đi thắng tuyệt đối, không cần tìm sâu hơn
            if current_eval >= SCORES['WIN_5']:
                break
            
            # Nếu hết thời gian, dừng tìm kiếm
            if (time.time() - start_time) > time_limit:
                break
        
        execution_time = (time.time() - start_time) * 1000  # Chuyển sang ms
        
        # Nếu không tìm thấy nước đi nào, lấy nước đi ngẫu nhiên (backup)
        if best_move is None and game.get_potential_moves():
            best_move = game.get_potential_moves()[0]
        
        return best_move, current_eval, execution_time, self.nodes_visited