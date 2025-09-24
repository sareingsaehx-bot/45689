import pygame
from projectile import Projectile
from fighter_class import Fighter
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

from characters import character_classes
from character_data import character_data

# สร้างตัวละคร 2 ตัวเพื่อทดสอบ
# Fighter(player, name, x, y, color)
# ดึงข้อมูลตัวละครจาก character_data
char_1_data = character_data[0] # ตัวละครแรก (นักรบ)
char_2_data = character_data[1] # ตัวละครที่สอง (จอมเวทย์)

fighter_1 = character_classes[char_1_data["name"]](1, char_1_data, 200, 310, char_1_data["color"])
fighter_2 = character_classes[char_2_data["name"]](2, char_2_data, 700, 310, char_2_data["color"])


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



from fighter_class import Fighter

