import pygame
import sys
import os

# เพิ่ม path ปัจจุบันเพื่อให้ import โมดูลอื่นๆ ได้
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from projectile import Projectile
from helper_character import HelperCharacter
from character_data import character_data
from characters import character_classes
from main_menu import MainMenu
from character_selection_screen import CharacterSelectionScreen

os.environ['SDL_VIDEODRIVER'] = 'windib' # ลองใช้ windib สำหรับ Windows
# เริ่มต้นการทำงานของ Pygame
pygame.init()

# ตั้งค่าขนาดหน้าจอ
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("ศึกยอดนักสู้ครอบครัว")

# ตั้งค่า Frame Rate (FPS)
clock = pygame.time.Clock()
FPS = 60

# กำหนดค่าสีที่ใช้บ่อย
RED = (255, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
BG_COLOR = (50, 50, 50)

# กำหนดฟอนต์สำหรับแสดงข้อความ
font = pygame.font.Font(None, 40)

# สร้างกลุ่มสำหรับเก็บกระสุนพลังงานและตัวละครเสริม
projectile_group = pygame.sprite.Group()
helper_character_group = pygame.sprite.Group()

class Fighter():
    def __init__(self, player, char_data, x, y):
        """
        ฟังก์ชันเริ่มต้นสำหรับสร้างตัวละคร
        """
        self.player = player
        self.name = char_data["name"]
        self.color = char_data["color"]
        self.special_move_name = char_data["special_move_name"]
        self.special_move_damage = char_data["special_move_damage"]
        
        self.rect = pygame.Rect(x, y, 80, 180)
        self.vel_y = 0
        self.jump = False
        self.attacking = False
        self.attack_cooldown = 0
        self.attack_damage = 10
        self.health = 100
        self.max_health = 100
        self.special_moves_count = 3  # เพิ่มจำนวนท่าไม้ตาย
        self.special_attack_cooldown = 0

    def attack(self, target):
        if self.attack_cooldown == 0:
            self.attacking = True
            self.attack_cooldown = 30
            
            # สร้าง hitbox สำหรับการโจมตี
            if self.player == 1:
                attack_rect = pygame.Rect(self.rect.right, self.rect.y, 50, self.rect.height)
            else:
                attack_rect = pygame.Rect(self.rect.left - 50, self.rect.y, 50, self.rect.height)
            
            # ตรวจสอบการชนกับเป้าหมาย
            if attack_rect.colliderect(target.rect):
                target.health -= self.attack_damage
                print(f"{target.name} ถูกโจมตี! พลังชีวิตเหลือ: {target.health}")
        else:
            self.attacking = False

    def update(self):
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        if self.special_attack_cooldown > 0:
            self.special_attack_cooldown -= 1
        if self.health <= 0:
            self.health = 0

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 180
            
            # กำหนดทิศทางของตัวละครเสริม
            direction = 1 if self.player == 1 else -1
            
            # กำหนดตำแหน่งของตัวละครเสริม
            helper_x = self.rect.centerx - (100 * direction)
            helper_y = SCREEN_HEIGHT - 110 - 100

            # สร้างตัวละครเสริม
            helper = HelperCharacter(helper_x, helper_y, direction, self.player, self.color)
            helper_character_group.add(helper)
            print(f"{self.name} เรียกตัวละครเสริม! เหลือ {self.special_moves_count} ครั้ง")

    def move(self, screen_width, screen_height, target):
        """
        ฟังก์ชันจัดการการเคลื่อนที่, การกระโดด, และแรงโน้มถ่วง
        """
        SPEED = 10
        GRAVITY = 2
        dx = 0
        dy = 0

        # รับค่าการกดปุ่มจากคีย์บอร์ด
        key = pygame.key.get_pressed()

        # การควบคุมตามหมายเลขผู้เล่น
        if self.player == 1:
            if key[pygame.K_a]:
                dx = -SPEED
            if key[pygame.K_d]:
                dx = SPEED
            if key[pygame.K_w] and not self.jump:
                self.vel_y = -30
                self.jump = True
            if key[pygame.K_s] and not self.attacking:
                self.attack(target)
            if key[pygame.K_e] and self.special_moves_count > 0 and self.special_attack_cooldown == 0:
                self.special_attack()
        
        elif self.player == 2:
            if key[pygame.K_LEFT]:
                dx = -SPEED
            if key[pygame.K_RIGHT]:
                dx = SPEED
            if key[pygame.K_UP] and not self.jump:
                self.vel_y = -30
                self.jump = True
            if key[pygame.K_DOWN] and not self.attacking:
                self.attack(target)
            if key[pygame.K_KP_ENTER] and self.special_moves_count > 0 and self.special_attack_cooldown == 0:
                self.special_attack()

        # คำนวณแรงโน้มถ่วง
        self.vel_y += GRAVITY
        dy += self.vel_y

        # ตรวจสอบไม่ให้ตัวละครเดินทะลุขอบจอ
        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > screen_width:
            dx = screen_width - self.rect.right
        
        # ตรวจสอบไม่ให้ตัวละครตกลงไปใต้พื้น
        if self.rect.bottom + dy > SCREEN_HEIGHT - 110:
            self.vel_y = 0
            self.jump = False
            dy = SCREEN_HEIGHT - 110 - self.rect.bottom

        # อัปเดตตำแหน่งของตัวละคร
        self.rect.x += dx
        self.rect.y += dy

    def draw(self, surface):
        """
        ฟังก์ชันสำหรับวาดตัวละครลงบนหน้าจอ
        """
        pygame.draw.rect(surface, self.color, self.rect)
        
        # วาดชื่อตัวละครเหนือหัว
        name_text = pygame.font.Font(None, 24).render(self.name, True, WHITE)
        name_rect = name_text.get_rect(center=(self.rect.centerx, self.rect.top - 10))
        surface.blit(name_text, name_rect)

def draw_health_bar(surface, x, y, health, max_health, color):
    bar_width = 300
    bar_height = 30
    ratio = health / max_health

    # วาดพื้นหลังของแถบพลังชีวิต
    pygame.draw.rect(surface, BLACK, (x, y, bar_width, bar_height))
    # วาดแถบพลังชีวิตจริง
    pygame.draw.rect(surface, color, (x, y, bar_width * ratio, bar_height))
    # วาดกรอบ
    pygame.draw.rect(surface, WHITE, (x, y, bar_width, bar_height), 2)

def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def draw_special_moves_count(surface, x, y, count, color):
    """วาดจำนวนท่าไม้ตายที่เหลือ"""
    for i in range(count):
        circle_x = x + (i * 25)
        pygame.draw.circle(surface, color, (circle_x, y), 10)
        pygame.draw.circle(surface, WHITE, (circle_x, y), 10, 2)

def main():
    # สถานะเกม
    game_state = "MAIN_MENU"  # MAIN_MENU, CHARACTER_SELECT, GAME, GAME_OVER
    
    # สร้างหน้าจอต่างๆ
    main_menu = MainMenu(screen, font)
    char_select = CharacterSelectionScreen(screen, font, character_data)
    
    # ตัวแปรเกม
    fighter_1 = None
    fighter_2 = None
    game_over = False
    winner = 0
    time_limit = 90
    current_time = 0
    
    run = True
    while run:
        clock.tick(FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if game_state == "MAIN_MENU":
                result = main_menu.handle_input(event)
                if result == "START_GAME":
                    game_state = "CHARACTER_SELECT"
                elif result == "EXIT_GAME":
                    run = False
            
            elif game_state == "CHARACTER_SELECT":
                if char_select.handle_input(event):
                    # เริ่มเกม
                    char1_data, char2_data = char_select.get_selected_characters()
                    
                    # สร้างตัวละครจากคลาสที่เลือก
                    char1_class = character_classes.get(char1_data["name"], Fighter)
                    char2_class = character_classes.get(char2_data["name"], Fighter)
                    
                    fighter_1 = char1_class(1, char1_data, 200, 310)
                    fighter_2 = char2_class(2, char2_data, 700, 310)
                    
                    game_state = "GAME"
                    game_over = False
                    winner = 0
                    current_time = 0
                    
                    # รีเซ็ตกลุ่ม sprite
                    projectile_group.empty()
                    helper_character_group.empty()
            
            elif game_state == "GAME_OVER":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:  # กด R เพื่อเล่นใหม่
                        game_state = "CHARACTER_SELECT"
                        char_select = CharacterSelectionScreen(screen, font, character_data)
                    elif event.key == pygame.K_m:  # กด M เพื่อกลับเมนู
                        game_state = "MAIN_MENU"
        
        # วาดหน้าจอตามสถานะ
        if game_state == "MAIN_MENU":
            main_menu.draw()
        
        elif game_state == "CHARACTER_SELECT":
            char_select.draw()
        
        elif game_state == "GAME":
            # วาดพื้นหลัง
            screen.fill(BG_COLOR)
            pygame.draw.rect(screen, (40, 30, 20), (0, SCREEN_HEIGHT - 110, SCREEN_WIDTH, 110))
            
            if not game_over:
                # อัปเดตเวลา
                current_time += 1
                remaining_time = max(0, time_limit - (current_time // FPS))
                
                # ตรวจสอบเงื่อนไขจบเกม
                if fighter_1.health <= 0:
                    winner = 2
                    game_over = True
                elif fighter_2.health <= 0:
                    winner = 1
                    game_over = True
                elif remaining_time <= 0:
                    game_over = True
                    if fighter_1.health > fighter_2.health:
                        winner = 1
                    elif fighter_2.health > fighter_1.health:
                        winner = 2
                    else:
                        winner = 0
                
                if not game_over:
                    # อัปเดตตัวละคร
                    fighter_1.update()
                    fighter_2.update()
                    fighter_1.move(SCREEN_WIDTH, SCREEN_HEIGHT, fighter_2)
                    fighter_2.move(SCREEN_WIDTH, SCREEN_HEIGHT, fighter_1)
                    
                    # อัปเดตกระสุนและตัวละครเสริม
                    projectile_group.update()
                    helper_character_group.update()
                    
                    # ตรวจสอบการชนของกระสุน
                    for projectile in projectile_group:
                        if projectile.rect.colliderect(fighter_1.rect) and fighter_1.player != projectile.owner_player_id:
                            fighter_1.health -= projectile.damage
                            projectile.kill()
                        if projectile.rect.colliderect(fighter_2.rect) and fighter_2.player != projectile.owner_player_id:
                            fighter_2.health -= projectile.damage
                            projectile.kill()
                    
                    # สร้างกระสุนจากตัวละครเสริม
                    for helper in helper_character_group:
                        if not helper.has_attacked and helper.lifetime == 50:
                            new_projectile = helper.fire_projectile()
                            projectile_group.add(new_projectile)
                            helper.has_attacked = True
                else:
                    game_state = "GAME_OVER"
            
            # วาดทุกอย่าง
            projectile_group.draw(screen)
            for helper in helper_character_group:
                helper.draw(screen)
            
            fighter_1.draw(screen)
            fighter_2.draw(screen)
            
            # วาด UI
            draw_health_bar(screen, 50, 50, fighter_1.health, fighter_1.max_health, fighter_1.color)
            draw_health_bar(screen, SCREEN_WIDTH - 350, 50, fighter_2.health, fighter_2.max_health, fighter_2.color)
            
            # วาดจำนวนท่าไม้ตาย
            draw_special_moves_count(screen, 50, 90, fighter_1.special_moves_count, fighter_1.color)
            draw_special_moves_count(screen, SCREEN_WIDTH - 125, 90, fighter_2.special_moves_count, fighter_2.color)
            
            # วาดเวลา
            remaining_time = max(0, time_limit - (current_time // FPS)) if not game_over else 0
            draw_text(f"เวลา: {remaining_time}", font, WHITE, SCREEN_WIDTH // 2 - 50, 50)
        
        elif game_state == "GAME_OVER":
            screen.fill(BLACK)
            
            # แสดงผลผู้ชนะ
            if winner == 1:
                winner_text = f"{fighter_1.name} ชนะ!"
                winner_color = fighter_1.color
            elif winner == 2:
                winner_text = f"{fighter_2.name} ชนะ!"
                winner_color = fighter_2.color
            else:
                winner_text = "เสมอ!"
                winner_color = WHITE
            
            # วาดข้อความผู้ชนะ
            winner_font = pygame.font.Font(None, 80)
            winner_surface = winner_font.render(winner_text, True, winner_color)
            winner_rect = winner_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            screen.blit(winner_surface, winner_rect)
            
            # วาดคำแนะนำ
            instruction_text = "กด R เพื่อเล่นใหม่ หรือ M เพื่อกลับเมนู"
            instruction_surface = font.render(instruction_text, True, WHITE)
            instruction_rect = instruction_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            screen.blit(instruction_surface, instruction_rect)
        
        pygame.display.update()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

