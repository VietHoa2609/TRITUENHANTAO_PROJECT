import pygame

# --- Cấu hình bàn cờ ---
BOARD_SIZE = 15
CELL_SIZE = 40
SIDEBAR_WIDTH = 300
WIDTH = BOARD_SIZE * CELL_SIZE + SIDEBAR_WIDTH
HEIGHT = BOARD_SIZE * CELL_SIZE

# --- Giá trị các ô ---
EMPTY = 0
PLAYER_X = 1  # Người chơi (thường là X)
PLAYER_O = 2  # AI (thường là O)

# --- Màu sắc (RGB) ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
WOOD_COLOR = (210, 180, 140)
LINE_COLOR = (60, 60, 60)
HIGHLIGHT_COLOR = (255, 0, 0) # Màu cho nước đi vừa mới đặt
TEXT_COLOR = (30, 30, 30)
SIDEBAR_COLOR = (240, 240, 240)

# --- Điểm số Heuristic (Bảng điểm để AI đánh giá thế trận) ---
# Chúng ta định nghĩa điểm cho các mẫu hình (Patterns)
# Điểm cao hơn cho AI (Tấn công) và điểm tương ứng cho đối thủ (Phòng ngự)

SCORES = {
    'WIN_5': 100000,         # 5 quân liên tiếp: Thắng tuyệt đối
    'ALIVE_4': 10000,        # 4 quân hở 2 đầu: Cực kỳ nguy hiểm
    'BLOCKED_4': 1500,       # 4 quân bị chặn 1 đầu
    'ALIVE_3': 1000,         # 3 quân hở 2 đầu: Tạo tiền đề cho bẫy 3-3
    'BLOCKED_3': 150,        # 3 quân bị chặn 1 đầu
    'ALIVE_2': 100,          # 2 quân hở 2 đầu
    'BLOCKED_2': 10,         # 2 quân bị chặn 1 đầu
}

# Khoảng cách để thuật toán Radius Search quét (giảm không gian tìm kiếm)
SEARCH_RADIUS = 2

# Cấu hình AI mặc định
DEFAULT_DEPTH = 3  # Độ sâu mặc định của cây Minimax

# --- Đường dẫn Assets (Hình ảnh/Âm thanh) ---
# Đảm bảo bạn có các file này trong thư mục assets/
IMAGE_BOARD = "assets/images/board.png"
IMAGE_X = "assets/images/x_stone.png"
IMAGE_O = "assets/images/o_stone.png"
SOUND_MOVE = "assets/sounds/move.wav"
SOUND_WIN = "assets/sounds/win.wav"