import pygame
from core.constants import *

class MenuUI:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.SysFont('Segoe UI', 40, bold=True)
        self.font_btn = pygame.font.SysFont('Segoe UI', 24, bold=True)
        
        # Định nghĩa các nút bấm
        button_w, button_h = 300, 60
        center_x = WIDTH // 2
        self.btn_pva = pygame.Rect(center_x - button_w//2, 200, button_w, button_h)
        self.btn_ava = pygame.Rect(center_x - button_w//2, 300, button_w, button_h)
        self.btn_exit = pygame.Rect(center_x - button_w//2, 400, button_w, button_h)

    def draw(self):
        self.screen.fill((44, 62, 80)) # Màu nền tối sang trọng
        
        # Vẽ tiêu đề
        title_surf = self.font_title.render("CARO AI AGENT SYSTEM", True, WHITE)
        self.screen.blit(title_surf, (WIDTH // 2 - title_surf.get_width() // 2, 80))

        # Vẽ các nút
        self._draw_button("PLAYER vs AI", self.btn_pva, (46, 204, 113))
        self._draw_button("AI vs AI (BENCHMARK)", self.btn_ava, (52, 152, 219))
        self._draw_button("EXIT GAME", self.btn_exit, (231, 76, 60))
        
        pygame.display.flip()

    def _draw_button(self, text, rect, color):
        # Hiệu ứng hover đơn giản
        mouse_pos = pygame.mouse.get_pos()
        if rect.collidepoint(mouse_pos):
            color = tuple(min(255, c + 30) for c in color)
            
        pygame.draw.rect(self.screen, color, rect, border_radius=10)
        btn_text = self.font_btn.render(text, True, WHITE)
        self.screen.blit(btn_text, (rect.centerx - btn_text.get_width() // 2, rect.centery - btn_text.get_height() // 2))

    def get_choice(self):
        """Vòng lặp menu để lấy lựa chọn của người dùng"""
        while True:
            self.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT"
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.btn_pva.collidepoint(event.pos): 
                        return "PVA"
                    if self.btn_ava.collidepoint(event.pos): 
                        return "AVA"
                    if self.btn_exit.collidepoint(event.pos): 
                        return "EXIT"
                    if self.btn_exit.collidepoint(event.pos): return "EXIT"