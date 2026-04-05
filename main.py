import pygame
import sys
from core.constants import *
from core.game_logic import CaroGame
from core.ai_engine import AIPlayer
from ui.board_ui import BoardUI
from ui.sidebar import SidebarUI
from ui.menu import MenuUI

class CaroMain:
    """Lớp chính quản lý game loop"""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Caro AI - Minimax + Alpha-Beta Pruning")
        
        self.clock = pygame.time.Clock()
        self.board_ui = BoardUI(self.screen)
        self.sidebar_ui = SidebarUI(self.screen)
        self.menu_ui = MenuUI(self.screen)
        
        self.reset_game()
        
        # Flag để kiểm soát AI thinking delay (không update liên tục)
        self.ai_thinking = False
        self.ai_delay_counter = 0

    def reset_game(self):
        """Đặt lại game về trạng thái ban đầu"""
        self.game = CaroGame()
        self.ai_player = AIPlayer(PLAYER_O)  # AI luôn đánh O
        self.ai_opponent = AIPlayer(PLAYER_X)  # Dùng cho chế độ AI vs AI
        self.game_state = "MENU"  # MENU, PLAYING, OVER
        self.mode = None
        self.last_move = None
        self.stats = {
            "algo": "Alpha-Beta Pruning",
            "nodes": 0,
            "eval": 0,
            "time": 0,
            "turn": PLAYER_X
        }
        self.winner = None
        self.ai_thinking = False

    def run(self):
        """Vòng lặp game chính"""
        running = True
        
        while running:
            if self.game_state == "MENU":
                choice = self.menu_ui.get_choice()
                if choice == "EXIT":
                    running = False
                else:
                    self.mode = choice
                    self.game_state = "PLAYING"
            
            elif self.game_state == "PLAYING":
                self.handle_events()
                self.update_ai()
                self.render()
            
            elif self.game_state == "OVER":
                self.handle_events()
                self.render()
            
            self.clock.tick(60)  # 60 FPS

        pygame.quit()
        sys.exit()

    def handle_events(self):
        """Xử lý sự kiện người dùng"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:  # 'R' để restart
                    self.reset_game()
                    self.game_state = "MENU"
                if event.key == pygame.K_u:  # 'U' để undo
                    if self.game.undo_move():
                        self.stats["turn"] = PLAYER_O if self.stats["turn"] == PLAYER_X else PLAYER_X
            
            # Xử lý click chuột - chỉ trong mode PVA và lượt người chơi
            if self.game_state == "PLAYING" and event.type == pygame.MOUSEBUTTONDOWN:
                # Kiểm tra xem click có trong vùng bàn cờ không
                if event.pos[0] < BOARD_SIZE * CELL_SIZE and event.pos[1] < BOARD_SIZE * CELL_SIZE:
                    # Chuyển vị trí pixel thành tọa độ ô
                    c = event.pos[0] // CELL_SIZE
                    r = event.pos[1] // CELL_SIZE
                    
                    # Mode PVA: Chỉ cho người chơi (X) đánh
                    if self.mode == "PVA" and self.stats["turn"] == PLAYER_X:
                        if self.game.make_move(r, c, PLAYER_X):
                            self.last_move = (r, c, PLAYER_X)
                            
                            # Kiểm tra thắng
                            if self.game.check_win(r, c):
                                self.winner = PLAYER_X
                                self.game_state = "OVER"
                                print(f"✓ PLAYER X WINS!")
                            else:
                                # Chuyển lượt cho AI
                                self.stats["turn"] = PLAYER_O
                                self.ai_thinking = True
                        else:
                            print("✗ Nước đi không hợp lệ!")

    def update_ai(self):
        """Xử lý lượt đánh của AI"""
        if self.game_state != "PLAYING":
            return
        
        if self.ai_thinking:
            self.ai_delay_counter += 1
            
            # Delay 10 frame để thấy được nước đi trước
            if self.ai_delay_counter < 10:
                pygame.display.set_caption(f"AI đang suy nghĩ... ({self.ai_delay_counter}/10)")
                return
            
            self.ai_delay_counter = 0
            current_player = self.stats["turn"]
            
            # Lựa chọn AI tương ứng
            if (self.mode == "PVA" and current_player == PLAYER_O) or self.mode == "AVA":
                active_ai = self.ai_player if current_player == PLAYER_O else self.ai_opponent
                
                print(f"\n{'='*50}")
                print(f"AI ({chr(88 if current_player == PLAYER_X else 79)}) đang suy nghĩ...")
                print(f"{'='*50}")
                
                # Thực hiện tìm kiếm nước đi
                move, score, exec_time, nodes = active_ai.get_best_move_iterative(
                    self.game, 
                    max_depth=3,  # Độ sâu tìm kiếm
                    time_limit=2.0  # Giới hạn thời gian 2 giây
                )
                
                if move:
                    r, c = move
                    self.game.make_move(r, c, current_player)
                    self.last_move = (r, c, current_player)
                    
                    # Cập nhật thống kê
                    self.stats.update({
                        "algo": "Alpha-Beta Pruning",
                        "nodes": nodes,
                        "eval": score,
                        "time": f"{exec_time:.1f}",
                        "turn": PLAYER_O if current_player == PLAYER_X else PLAYER_X
                    })
                    
                    # In debug info
                    print(f"Nước đánh: ({r}, {c})")
                    print(f"Điểm đánh giá: {score}")
                    print(f"Node duyệt: {nodes}")
                    print(f"Thời gian: {exec_time:.2f}ms")
                    
                    # Kiểm tra thắng
                    if self.game.check_win(r, c):
                        self.winner = current_player
                        self.game_state = "OVER"
                        player_name = "PLAYER X" if current_player == PLAYER_X else "AI (O)"
                        print(f"✓ {player_name} WINS!")
                    else:
                        # Kiểm tra xem còn nước đi không
                        if not self.game.get_potential_moves():
                            self.game_state = "OVER"
                            self.winner = 0  # Hòa
                            print("✓ DRAW (Hòa)")
                else:
                    print("✗ AI không tìm thấy nước đi!")
                    self.ai_thinking = False
            
            self.ai_thinking = False
            pygame.display.set_caption("Caro AI - Minimax + Alpha-Beta Pruning")

    def render(self):
        """Vẽ game"""
        # Vẽ bàn cờ
        self.board_ui.draw_grid()
        self.board_ui.draw_pieces(self.game.board)
        self.board_ui.highlight_last_move(self.last_move)
        
        # Vẽ sidebar thống kê
        self.sidebar_ui.draw(self.stats)
        
        # Nếu game over, vẽ thông báo thắng
        if self.game_state == "OVER":
            self.draw_game_over()
        
        # Cập nhật màn hình
        pygame.display.flip()

    def draw_game_over(self):
        """Vẽ màn hình game over"""
        # Vẽ overlay tối
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # Vẽ thông báo thắng
        font_large = pygame.font.SysFont('Arial', 64, bold=True)
        font_small = pygame.font.SysFont('Arial', 32)
        
        if self.winner == 0:
            txt_main = "GAME DRAW"
            color = (255, 255, 0)
        else:
            player_name = "PLAYER X" if self.winner == PLAYER_X else "AI (O)"
            txt_main = f"{player_name} WINS!"
            color = (0, 255, 0) if self.winner == PLAYER_X else (255, 100, 100)
        
        surf_main = font_large.render(txt_main, True, color)
        self.screen.blit(surf_main, (WIDTH // 2 - surf_main.get_width() // 2, HEIGHT // 2 - 60))
        
        # Hướng dẫn
        txt_hint = "Press 'R' to Restart or 'Esc' to Menu"
        surf_hint = font_small.render(txt_hint, True, (200, 200, 200))
        self.screen.blit(surf_hint, (WIDTH // 2 - surf_hint.get_width() // 2, HEIGHT // 2 + 60))


if __name__ == "__main__":
    app = CaroMain()
    app.run()