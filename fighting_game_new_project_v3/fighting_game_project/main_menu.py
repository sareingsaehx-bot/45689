import pygame

class MainMenu:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font
        self.title_font = pygame.font.Font(None, 100)
        self.options = ["เริ่มเกม", "ออกจากเกม"]
        self.selected_option = 0

    def draw(self):
        self.screen.fill((0, 0, 0))  # Black background

        # Title
        title_text = self.title_font.render("ศึกยอดนักสู้ครอบครัว", True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() // 4))
        self.screen.blit(title_text, title_rect)

        # Options
        for i, option in enumerate(self.options):
            color = (255, 255, 255)  # White
            if i == self.selected_option:
                color = (255, 255, 0)  # Yellow for selected option
            
            option_text = self.font.render(option, True, color)
            option_rect = option_text.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() // 2 + i * 60))
            self.screen.blit(option_text, option_rect)
        
        # Instructions
        instruction_text = pygame.font.Font(None, 30).render("ใช้ลูกศรขึ้น/ลง เพื่อเลือก, Enter เพื่อยืนยัน", True, (200, 200, 200))
        instruction_rect = instruction_text.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() - 50))
        self.screen.blit(instruction_text, instruction_rect)

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN:  # Enter key
                if self.selected_option == 0:  # Start Game
                    return "START_GAME"
                elif self.selected_option == 1:  # Exit Game
                    return "EXIT_GAME"
        return None

