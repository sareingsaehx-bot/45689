import pygame

class CharacterSelectionScreen:
    def __init__(self, screen, font, character_data):
        self.screen = screen
        self.font = font
        self.character_data = character_data
        self.selected_player1 = 0
        self.selected_player2 = 1
        self.player1_locked = False
        self.player2_locked = False

        self.title_font = pygame.font.Font(None, 70)
        self.instruction_font = pygame.font.Font(None, 30)

    def draw(self):
        self.screen.fill((0, 0, 0))  # Black background

        # Title
        title_text = self.title_font.render("เลือกตัวละคร", True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(self.screen.get_width() // 2, 50))
        self.screen.blit(title_text, title_rect)

        # Player labels
        p1_label = self.font.render("ผู้เล่น 1", True, (255, 0, 0))
        p1_rect = p1_label.get_rect(center=(self.screen.get_width() // 4, 120))
        self.screen.blit(p1_label, p1_rect)

        p2_label = self.font.render("ผู้เล่น 2", True, (0, 0, 255))
        p2_rect = p2_label.get_rect(center=(self.screen.get_width() * 3 // 4, 120))
        self.screen.blit(p2_label, p2_rect)

        # Instructions
        p1_inst_text = self.instruction_font.render("A/D เพื่อเลือก, S เพื่อยืนยัน", True, (255, 255, 255))
        p1_inst_rect = p1_inst_text.get_rect(center=(self.screen.get_width() // 4, self.screen.get_height() - 60))
        self.screen.blit(p1_inst_text, p1_inst_rect)

        p2_inst_text = self.instruction_font.render("ซ้าย/ขวา เพื่อเลือก, ลง เพื่อยืนยัน", True, (255, 255, 255))
        p2_inst_rect = p2_inst_text.get_rect(center=(self.screen.get_width() * 3 // 4, self.screen.get_height() - 60))
        self.screen.blit(p2_inst_text, p2_inst_rect)

        # Character grid (2 rows, 4 columns)
        char_width = 120
        char_height = 100
        cols = 4
        rows = 2
        spacing_x = 20
        spacing_y = 20
        
        total_width = cols * char_width + (cols - 1) * spacing_x
        total_height = rows * char_height + (rows - 1) * spacing_y
        
        start_x = (self.screen.get_width() - total_width) // 2
        start_y = 180

        for i, char in enumerate(self.character_data):
            row = i // cols
            col = i % cols
            
            char_x = start_x + col * (char_width + spacing_x)
            char_y = start_y + row * (char_height + spacing_y)
            
            char_rect = pygame.Rect(char_x, char_y, char_width, char_height)
            
            # Draw character box
            pygame.draw.rect(self.screen, char["color"], char_rect)
            pygame.draw.rect(self.screen, (255, 255, 255), char_rect, 3)  # Border

            # Draw character name
            name_text = pygame.font.Font(None, 28).render(char["name"], True, (255, 255, 255))
            name_rect = name_text.get_rect(center=(char_rect.centerx, char_rect.centery - 10))
            self.screen.blit(name_text, name_rect)
            
            # Draw special move name
            special_text = pygame.font.Font(None, 20).render(char["special_move_name"], True, (200, 200, 200))
            special_rect = special_text.get_rect(center=(char_rect.centerx, char_rect.centery + 15))
            self.screen.blit(special_text, special_rect)

            # Highlight selected characters
            if i == self.selected_player1:
                pygame.draw.rect(self.screen, (255, 0, 0), char_rect, 5)  # Red highlight for P1
                if not self.player1_locked:
                    # Draw selection indicator
                    pygame.draw.circle(self.screen, (255, 0, 0), (char_rect.left + 15, char_rect.top + 15), 8)
                    pygame.draw.circle(self.screen, (255, 255, 255), (char_rect.left + 15, char_rect.top + 15), 8, 2)
            
            if i == self.selected_player2:
                pygame.draw.rect(self.screen, (0, 0, 255), char_rect, 5)  # Blue highlight for P2
                if not self.player2_locked:
                    # Draw selection indicator
                    pygame.draw.circle(self.screen, (0, 0, 255), (char_rect.right - 15, char_rect.top + 15), 8)
                    pygame.draw.circle(self.screen, (255, 255, 255), (char_rect.right - 15, char_rect.top + 15), 8, 2)

            # Show locked status
            if i == self.selected_player1 and self.player1_locked:
                locked_text = self.instruction_font.render("P1 ✓", True, (0, 255, 0))
                locked_rect = locked_text.get_rect(center=(char_rect.left + 20, char_rect.top + 15))
                self.screen.blit(locked_text, locked_rect)
            
            if i == self.selected_player2 and self.player2_locked:
                locked_text = self.instruction_font.render("P2 ✓", True, (0, 255, 0))
                locked_rect = locked_text.get_rect(center=(char_rect.right - 20, char_rect.top + 15))
                self.screen.blit(locked_text, locked_rect)

        # Show ready status
        if self.player1_locked and self.player2_locked:
            ready_text = self.title_font.render("กด Enter เพื่อเริ่มเกม!", True, (0, 255, 0))
            ready_rect = ready_text.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() - 30))
            self.screen.blit(ready_text, ready_rect)

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if not self.player1_locked:
                if event.key == pygame.K_a:
                    self.selected_player1 = (self.selected_player1 - 1) % len(self.character_data)
                elif event.key == pygame.K_d:
                    self.selected_player1 = (self.selected_player1 + 1) % len(self.character_data)
                elif event.key == pygame.K_s:
                    if self.selected_player1 != self.selected_player2 or self.player2_locked:
                        self.player1_locked = True
            
            if not self.player2_locked:
                if event.key == pygame.K_LEFT:
                    self.selected_player2 = (self.selected_player2 - 1) % len(self.character_data)
                elif event.key == pygame.K_RIGHT:
                    self.selected_player2 = (self.selected_player2 + 1) % len(self.character_data)
                elif event.key == pygame.K_DOWN:
                    if self.selected_player1 != self.selected_player2 or self.player1_locked:
                        self.player2_locked = True
            
            # Start game when both players are ready and Enter is pressed
            if self.player1_locked and self.player2_locked and event.key == pygame.K_RETURN:
                return True
        
        return False

    def get_selected_characters(self):
        return self.character_data[self.selected_player1], self.character_data[self.selected_player2]

