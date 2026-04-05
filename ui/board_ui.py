import pygame
from core.constants import *

class BoardUI:
    def __init__(self, screen):
        self.screen = screen
        # Load hình ảnh từ thư mục assets/images/ theo sơ đồ
        try:
            self.board_img = pygame.image.load(IMAGE_BOARD)
            self.board_img = pygame.transform.scale(self.board_img, (BOARD_SIZE * CELL_SIZE, BOARD_SIZE * CELL_SIZE))
            self.x_img = pygame.image.load(IMAGE_X)
            self.x_img = pygame.transform.smoothscale(self.x_img, (CELL_SIZE - 4, CELL_SIZE - 4))
            self.o_img = pygame.image.load(IMAGE_O)
            self.o_img = pygame.transform.smoothscale(self.o_img, (CELL_SIZE - 4, CELL_SIZE - 4))
        except:
            self.board_img = None
            print("Cảnh báo: Không tìm thấy hình ảnh trong assets/images/, sẽ vẽ bằng màu cơ bản.")

    def draw_grid(self):
        """Vẽ nền bàn cờ và các đường kẻ lưới"""
        if self.board_img:
            self.screen.blit(self.board_img, (0, 0))
        else:
            self.screen.fill(WOOD_COLOR, (0, 0, BOARD_SIZE * CELL_SIZE, HEIGHT))
        
        for i in range(BOARD_SIZE + 1):
            # Vẽ đường kẻ dọc và ngang
            pygame.draw.line(self.screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, BOARD_SIZE * CELL_SIZE))
            pygame.draw.line(self.screen, LINE_COLOR, (0, i * CELL_SIZE), (BOARD_SIZE * CELL_SIZE, i * CELL_SIZE))

    def draw_pieces(self, board_matrix):
        """Duyệt ma trận và vẽ quân X/O"""
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                pos = (c * CELL_SIZE + 2, r * CELL_SIZE + 2)
                if board_matrix[r][c] == PLAYER_X:
                    if self.board_img: self.screen.blit(self.x_img, pos)
                    else: pygame.draw.line(self.screen, BLACK, (pos[0]+5, pos[1]+5), (pos[0]+30, pos[1]+30), 3)
                elif board_matrix[r][c] == PLAYER_O:
                    if self.board_img: self.screen.blit(self.o_img, pos)
                    else: pygame.draw.circle(self.screen, HIGHLIGHT_COLOR, (c*CELL_SIZE+20, r*CELL_SIZE+20), 15, 3)

    def highlight_last_move(self, last_move):
        """Vẽ khung đỏ quanh nước đi mới nhất để dễ quan sát"""
        if last_move:
            r, c, _ = last_move
            rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(self.screen, HIGHLIGHT_COLOR, rect, 2)