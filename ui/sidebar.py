import pygame
from core.constants import *

class SidebarUI:
    def __init__(self, screen):
        self.screen = screen
        # Khởi tạo Font chữ (Sử dụng Segoe UI hoặc Consolas cho vẻ hiện đại)
        try:
            self.title_font = pygame.font.SysFont('Segoe UI', 24, bold=True)
            self.label_font = pygame.font.SysFont('Segoe UI', 18, bold=True)
            self.value_font = pygame.font.SysFont('Consolas', 18)
        except:
            self.title_font = pygame.font.SysFont('Arial', 24, bold=True)
            self.label_font = pygame.font.SysFont('Arial', 18, bold=True)
            self.value_font = pygame.font.SysFont('Courier', 18)

    def draw(self, stats):
        """
        Vẽ bảng thống kê Benchmark bên phải bàn cờ.
        stats: Dictionary chứa các thông tin từ AI Engine
        """
        # 1. Vẽ nền cho Sidebar
        sidebar_x = BOARD_SIZE * CELL_SIZE
        sidebar_rect = pygame.Rect(sidebar_x, 0, SIDEBAR_WIDTH, HEIGHT)
        pygame.draw.rect(self.screen, SIDEBAR_COLOR, sidebar_rect)
        
        # Vẽ đường biên ngăn cách với bàn cờ
        pygame.draw.line(self.screen, BLACK, (sidebar_x, 0), (sidebar_x, HEIGHT), 2)

        # 2. Vẽ Tiêu đề
        title_surf = self.title_font.render("AI ANALYTICS", True, (44, 62, 80))
        self.screen.blit(title_surf, (sidebar_x + 30, 30))
        
        # Vẽ đường gạch chân tiêu đề
        pygame.draw.line(self.screen, (52, 152, 219), (sidebar_x + 30, 65), (sidebar_x + 230, 65), 3)

        # 3. Hiển thị các thông số Benchmark
        # Cấu trúc: [Tên hiển thị, Key trong dict stats, Đơn vị]
        metrics = [
            ("Algorithm:", "algo", ""),
            ("Nodes Visited:", "nodes", ""),
            ("Static Eval:", "eval", " pts"),
            ("Exec Time:", "time", " ms"),
            ("Current Turn:", "turn", "")
        ]

        y_offset = 100
        for label, key, unit in metrics:
            # Lấy giá trị từ dict stats
            value = stats.get(key, "N/A")
            
            # Định dạng số cho Nodes Visited (thêm dấu phẩy phân cách hàng nghìn)
            if key == "nodes" and isinstance(value, int):
                value = f"{value:,}"
            elif key == "time" and isinstance(value, (int, float)):
                value = f"{value:.2f}"
            
            # Vẽ Label (Nhãn)
            label_surf = self.label_font.render(label, True, (127, 140, 141))
            self.screen.blit(label_surf, (sidebar_x + 20, y_offset))
            
            # Vẽ Value (Giá trị) - Thụt lề một chút để đẹp hơn
            value_surf = self.value_font.render(f"{value}{unit}", True, (41, 128, 185))
            self.screen.blit(value_surf, (sidebar_x + 40, y_offset + 25))
            
            y_offset += 70 # Khoảng cách giữa các mục

        # 4. Khu vực hướng dẫn phím tắt (Ở dưới cùng)
        footer_y = HEIGHT - 80
        pygame.draw.rect(self.screen, (220, 220, 220), (sidebar_x + 10, footer_y, SIDEBAR_WIDTH - 20, 60), border_radius=10)
        
        hint_text = [
            "Press 'R' to Restart",
            "Press 'U' to Undo"
        ]
        
        for i, text in enumerate(hint_text):
            hint_surf = self.value_font.render(text, True, (100, 100, 100))
            self.screen.blit(hint_surf, (sidebar_x + 30, footer_y + 10 + (i * 20)))
