import pygame
from projectile import Projectile
from helper_character import HelperCharacter

# สร้างกลุ่มสำหรับเก็บกระสุนพลังงานและตัวละครเสริม
projectile_group = pygame.sprite.Group()
helper_character_group = pygame.sprite.Group()

# --- ขั้นตอนที่ 1: ตั้งค่าโปรเจกต์และโครงสร้างพื้นฐาน ---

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
BG_COLOR = (50, 50, 50) # พื้นหลังสีเทาเข้ม

# กำหนดฟอนต์สำหรับแสดงข้อความ
font = pygame.font.Font(None, 40) # None คือใช้ฟอนต์เริ่มต้นของ Pygame, 40 คือขนาด

# ตัวแปรสำหรับจับเวลาและสถานะเกม
game_over = False
winner = 0 # 0 = ยังไม่มีผู้ชนะ, 1 = ผู้เล่น 1 ชนะ, 2 = ผู้เล่น 2 ชนะ
time_limit = 90 # เวลาจำกัด 90 วินาที
current_time = 0 # เวลาที่ผ่านไปในเกม (เป็นเฟรม)

# --- ขั้นตอนที่ 2: สร้างคลาสตัวละคร (Fighter Class) ---

class Fighter():
    def __init__(self, player, name, x, y, color):
        """
        ฟังก์ชันเริ่มต้นสำหรับสร้างตัวละคร
        - player: 1 หรือ 2
        - name: ชื่อตัวละคร (เราจะใช้ในอนาคต)
        - x, y: ตำแหน่งเริ่มต้น
        - color: สีของสี่เหลี่ยม (ใช้ชั่วคราว)
        """
        self.player = player
        self.name = name
        self.rect = pygame.Rect(x, y, 80, 180) # สร้างสี่เหลี่ยม (x, y, width, height)
        self.vel_y = 0
        self.jump = False
        self.attacking = False
        self.attack_cooldown = 0
        self.attack_damage = 10
        self.health = 100
        self.special_moves_count = 2 # จำนวนท่าไม้ตายที่ใช้ได้
        self.special_attack_cooldown = 0 # Cooldown สำหรับท่าไม้ตาย
        self.color = color # สีสำหรับแสดงผลชั่วคราว

    def attack(self, target):
        if self.attack_cooldown == 0:
            self.attacking = True
            self.attack_cooldown = 30 # ตั้งค่า cooldown 30 เฟรม (0.5 วินาที ที่ 60 FPS)
            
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
            # เพิ่มโค้ดสำหรับจัดการเมื่อตัวละครตายในอนาคต

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 180 # Cooldown 3 วินาที (180 เฟรม)
            
            # กำหนดทิศทางของตัวละครเสริม
            direction = 1 if self.player == 1 else -1
            
            # กำหนดตำแหน่งของตัวละครเสริม
            helper_x = self.rect.centerx - (100 * direction) # ให้ปรากฏด้านหลังตัวละครหลัก
            helper_y = SCREEN_HEIGHT - 110 - 100 # ให้ยืนอยู่บนพื้น

            # สร้างตัวละครเสริม
            helper = HelperCharacter(helper_x, helper_y, direction, self.player, self.color)
            helper_character_group.add(helper)
            print(f"{self.name} เรียกตัวละครเสริม! เหลือ {self.special_moves_count} ครั้ง")

    def move(self, screen_width, screen_height):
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
            # เคลื่อนที่ซ้าย-ขวา (ปุ่ม A, D)
            if key[pygame.K_a]:
                dx = -SPEED
            if key[pygame.K_d]:
                dx = SPEED
            # กระโดด (ปุ่ม W)
            if key[pygame.K_w] and not self.jump:
                self.vel_y = -30
                self.jump = True
            # โจมตี (ปุ่ม S)
            if key[pygame.K_s] and not self.attacking:
                self.attack(fighter_2 if self.player == 1 else fighter_1) # เรียกฟังก์ชัน attack
            # ท่าไม้ตาย (ปุ่ม E)
            if key[pygame.K_e] and self.special_moves_count > 0 and self.special_attack_cooldown == 0:
                self.special_attack()
        
        elif self.player == 2:
            # เคลื่อนที่ซ้าย-ขวา (ปุ่มลูกศร)
            if key[pygame.K_LEFT]:
                dx = -SPEED
            if key[pygame.K_RIGHT]:
                dx = SPEED
            # กระโดด (ปุ่มลูกศรขึ้น)
            if key[pygame.K_UP] and not self.jump:
                self.vel_y = -30
                self.jump = True
            # โจมตี (ปุ่ม DOWN)
            if key[pygame.K_DOWN] and not self.attacking:
                self.attack(fighter_1 if self.player == 2 else fighter_2) # เรียกฟังก์ชัน attack
            # ท่าไม้ตาย (ปุ่ม NUMPAD_ENTER)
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
        # (SCREEN_HEIGHT - 110 คือระดับพื้นดิน)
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
        # วาดสี่เหลี่ยมแทนตัวละคร (ชั่วคราว)
        pygame.draw.rect(surface, self.color, self.rect)

# ฟังก์ชันสำหรับวาดแถบพลังชีวิต
def draw_health_bar(surface, x, y, health, max_health, color):
    bar_width = 300
    bar_height = 30
    ratio = health / max_health

    # วาดพื้นหลังของแถบพลังชีวิต (สีดำ)
    pygame.draw.rect(surface, BLACK, (x, y, bar_width, bar_height))
    # วาดแถบพลังชีวิตจริง (ตามสีที่กำหนด)
    pygame.draw.rect(surface, color, (x, y, bar_width * ratio, bar_height))

# ฟังก์ชันสำหรับแสดงข้อความบนหน้าจอ
def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# สร้างตัวละคร 2 ตัวเพื่อทดสอบ
# Fighter(player, name, x, y, color)
fighter_1 = Fighter(1, "ผู้เล่น 1", 200, 310, RED)
fighter_2 = Fighter(2, "ผู้เล่น 2", 700, 310, BLUE)

# Game Loop (หัวใจของเกม)
run = True
while run:
    
    # ควบคุมความเร็วของเกม
    clock.tick(FPS)

    # วาดพื้นหลัง
    screen.fill(BG_COLOR)
    
    # วาดพื้นดิน
    pygame.draw.rect(screen, (40, 30, 20), (0, SCREEN_HEIGHT - 110, SCREEN_WIDTH, 110))

    # วาดแถบพลังชีวิต
    draw_health_bar(screen, 50, 50, fighter_1.health, 100, RED)
    draw_health_bar(screen, SCREEN_WIDTH - 350, 50, fighter_2.health, 100, BLUE)

    # รับ Event ต่างๆ เช่น การปิดหน้าต่าง
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    if not game_over:
        # อัปเดตเวลา
        current_time += 1
        remaining_time = max(0, time_limit - (current_time // FPS))

        # ตรวจสอบเงื่อนไขจบเกม (พลังชีวิตหมด หรือหมดเวลา)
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
                winner = 0 # เสมอ

        # เรียกใช้ฟังก์ชัน update และ move ของตัวละคร
        fighter_1.update()
        fighter_2.update()
        fighter_1.move(SCREEN_WIDTH, SCREEN_HEIGHT)
        fighter_2.move(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # อัปเดตและวาดกระสุนพลังงาน
        projectile_group.update()
        projectile_group.draw(screen)

        # อัปเดตและวาดตัวละครเสริม
        helper_character_group.update()
        for helper in helper_character_group:
            helper.draw(screen) # ต้องเพิ่ม draw method ใน HelperCharacter
            # ตรวจสอบว่าตัวละครเสริมยิงกระสุนแล้วหรือยัง และยังอยู่ในช่วงเวลาที่ควรยิง
            if not helper.has_attacked and helper.lifetime == 50: # ยิงหลังจากปรากฏตัวเล็กน้อย
                new_projectile = helper.fire_projectile()
                projectile_group.add(new_projectile)
                helper.has_attacked = True # ตั้งค่าว่ายิงแล้ว

        # วาดตัวละคร
        fighter_1.draw(screen)
        fighter_2.draw(screen)

        # ตรวจสอบการชนของกระสุนพลังงานกับตัวละคร
        for projectile in projectile_group:
            if projectile.rect.colliderect(fighter_1.rect) and fighter_1.player != projectile.owner_player_id:
                fighter_1.health -= projectile.damage
                print(f"{fighter_1.name} ถูกท่าไม้ตาย! พลังชีวิตเหลือ: {fighter_1.health}")
                projectile.kill()
            if projectile.rect.colliderect(fighter_2.rect) and fighter_2.player != projectile.owner_player_id:
                fighter_2.health -= projectile.damage
                print(f"{fighter_2.name} ถูกท่าไม้ตาย! พลังชีวิตเหลือ: {fighter_2.health}")
                projectile.kill()
    else:
        # แสดงผลเมื่อเกมจบ
        if winner == 1:
            draw_text("ผู้เล่น 1 ชนะ!", font, WHITE, SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50)
        elif winner == 2:
            draw_text("ผู้เล่น 2 ชนะ!", font, WHITE, SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50)
        else:
            draw_text("เสมอ!", font, WHITE, SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT // 2 - 50)

    # แสดงเวลาที่เหลือ
    draw_text(f"เวลา: {remaining_time}", font, WHITE, SCREEN_WIDTH // 2 - 50, 50)

    # อัปเดตการแสดงผลทั้งหมด
    pygame.display.update()

# เมื่อจบ Loop ให้ปิด Pygame
pygame.quit()


