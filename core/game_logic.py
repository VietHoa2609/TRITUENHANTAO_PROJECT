from core.constants import BOARD_SIZE, EMPTY, SEARCH_RADIUS, PLAYER_X, PLAYER_O

class CaroGame:
    """Lớp quản lý logic trò chơi Caro (Gomoku)"""
    
    def __init__(self):
        # Khởi tạo bàn cờ 15x15 với các ô trống (0)
        self.board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.history = []  # Lưu lịch sử nước đi [(r, c, player), ...]
        self.move_count = 0  # Số nước đi hiện tại (dùng cho AI tối ưu đầu trò)

    def is_valid_move(self, row, col):
        """Kiểm tra nước đi có nằm trong bàn cờ và ô đó có trống không"""
        return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE and self.board[row][col] == EMPTY

    def make_move(self, row, col, player):
        """Đặt quân cờ lên bàn và lưu vào lịch sử"""
        if self.is_valid_move(row, col):
            self.board[row][col] = player
            self.history.append((row, col, player))
            self.move_count += 1
            return True
        return False

    def undo_move(self):
        """Hoàn tác nước đi (Rất quan trọng cho thuật toán Minimax)"""
        if self.history:
            row, col, player = self.history.pop()
            self.board[row][col] = EMPTY
            self.move_count -= 1
            return True
        return False

    def count_consecutive(self, r, c, dx, dy, player):
        """
        Thuật toán DFS/Đệ quy: Đếm số quân liên tiếp theo một hướng (dx, dy).
        Đây là một dạng DFS đơn giản trên lưới để tìm độ dài chuỗi quân cùng màu.
        """
        nr, nc = r + dx, c + dy
        # Điều kiện dừng: Ra ngoài biên hoặc không phải quân của mình
        if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE and self.board[nr][nc] == player:
            return 1 + self.count_consecutive(nr, nc, dx, dy, player)
        return 0

    def check_win(self, row, col):
        """Kiểm tra xem nước đi vừa hạ có tạo thành 5 quân liên tiếp không"""
        player = self.board[row][col]
        if player == EMPTY: 
            return False

        # 4 hướng cần kiểm tra: Ngang, Dọc, Chéo xuôi, Chéo ngược
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

        for dx, dy in directions:
            # Đếm về hai phía của hướng đó (ví dụ: sang trái và sang phải)
            count = 1 + self.count_consecutive(row, col, dx, dy, player) + \
                        self.count_consecutive(row, col, -dx, -dy, player)
            
            if count >= 5:  # Luật Caro cơ bản là 5 quân liên tiếp
                return True
        return False

    def get_potential_moves(self, priority=True):
        """
        RADIUS SEARCH: Chỉ lấy các ô trống trong bán kính SEARCH_RADIUS (2 ô)
        quanh các quân cờ đã đặt. Giảm không gian tìm kiếm từ 225 → ~30 ô.
        
        Args:
            priority: Nếu True, sắp xếp sao cho ô gần trung tâm được ưu tiên
        """
        potential = set()
        has_stones = False
        
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c] != EMPTY:
                    has_stones = True
                    # Quét vùng lân cận quân cờ hiện tại
                    for dr in range(-SEARCH_RADIUS, SEARCH_RADIUS + 1):
                        for dc in range(-SEARCH_RADIUS, SEARCH_RADIUS + 1):
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE and self.board[nr][nc] == EMPTY:
                                potential.add((nr, nc))
        
        # Nếu bàn cờ trống, ưu tiên đánh ở giữa bàn cờ
        if not has_stones:
            return [(BOARD_SIZE // 2, BOARD_SIZE // 2)]
        
        # Sắp xếp ưu tiên nước đi ở gần trung tâm bàn cờ
        if priority:
            center = BOARD_SIZE // 2
            moves = list(potential)
            moves.sort(key=lambda pos: (pos[0] - center)**2 + (pos[1] - center)**2)
            return moves
            
        return list(potential)

    def get_board_state(self):
        """Trả về bản sao của ma trận bàn cờ hiện tại"""
        return [row[:] for row in self.board]
    
    def reset(self):
        """Đặt lại trò chơi"""
        self.board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.history = []
        self.move_count = 0