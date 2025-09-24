import pygame
from fighter_class import Fighter

from helper_character import HelperCharacter
from projectile import Projectile

# These global variables will be set by main.py or mocked during testing.
# They are declared here to avoid circular imports with main.py.
projectile_group = None
helper_character_group = None
SCREEN_HEIGHT = 600 # Default, will be updated by main.py
SCREEN_WIDTH = 1000 # Default, will be updated by main.py


class Warrior(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)
        # สามารถเพิ่มคุณสมบัติเฉพาะของนักรบได้ที่นี่

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 180 # Cooldown 3 วินาที (180 เฟรม)
            
            # ท่าพิเศษ: พุ่งทะลวง (สร้าง Projectile ที่เคลื่อนที่เร็ว)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(self.rect.centerx + (self.rect.width // 2 * direction), 
                                    self.rect.centery, direction, self.color, self.player, self.special_move_damage)
            projectile.speed = 25 # พุ่งเร็วขึ้น
            projectile_group.add(projectile)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Mage(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)
        # สามารถเพิ่มคุณสมบัติเฉพาะของจอมเวทย์ได้ที่นี่

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 180 # Cooldown 3 วินาที (180 เฟรม)
            
            # ท่าพิเศษ: ลูกไฟ (สร้าง Projectile ที่มีขนาดใหญ่ขึ้น)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(self.rect.centerx + (self.rect.width // 2 * direction), 
                                    self.rect.centery, direction, self.color, self.player, self.special_move_damage)
            projectile.image = pygame.Surface([30, 30]) # ลูกไฟขนาดใหญ่
            projectile.image.fill(self.color)
            projectile_group.add(projectile)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Ninja(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 180

            # ท่าพิเศษ: ดาวกระจาย (สร้าง Projectile หลายอัน)
            direction = 1 if self.player == 1 else -1
            for i in range(3):
                projectile = Projectile(self.rect.centerx + (self.rect.width // 2 * direction), 
                                        self.rect.centery - 20 + (i * 20), direction, self.color, self.player, self.special_move_damage)
                projectile_group.add(projectile)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Knight(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 240 # Cooldown นานขึ้นเล็กน้อย

            # ท่าพิเศษ: โล่สะท้อน (สร้าง HelperCharacter ที่บล็อกการโจมตีชั่วคราว)
            direction = 1 if self.player == 1 else -1
            helper_x = self.rect.centerx + (50 * direction)
            helper_y = SCREEN_HEIGHT - 110 - 100
            helper = HelperCharacter(helper_x, helper_y, direction, self.player, self.color, self.special_move_damage)
            helper.lifetime = 120 # อยู่ได้นานขึ้น
            helper.image = pygame.Surface([80, 120]) # โล่ขนาดใหญ่
            helper.image.fill((150, 150, 150)) # สีเทาสำหรับโล่
            helper_character_group.add(helper)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Gunner(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 120 # Cooldown สั้นลง

            # ท่าพิเศษ: ยิงรัว (สร้าง Projectile ที่ยิงต่อเนื่อง)
            direction = 1 if self.player == 1 else -1
            for i in range(5):
                projectile = Projectile(self.rect.centerx + (self.rect.width // 2 * direction) + (i * 10 * direction), 
                                        self.rect.centery, direction, self.color, self.player, self.special_move_damage)
                projectile.speed = 20
                projectile_group.add(projectile)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Robot(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 200

            # ท่าพิเศษ: เลเซอร์ (สร้าง Projectile ที่กว้างและแรง)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(self.rect.centerx + (self.rect.width // 2 * direction), 
                                    self.rect.centery, direction, self.color, self.player, self.special_move_damage * 1.5) # แรงขึ้น
            projectile.image = pygame.Surface([50, 20]) # เลเซอร์กว้าง
            projectile.image.fill(self.color)
            projectile_group.add(projectile)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Samurai(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 150

            # ท่าพิเศษ: ฟันดาบเร็ว (โจมตีระยะประชิดหลายครั้ง)
            direction = 1 if self.player == 1 else -1
            # จำลองการฟัน 3 ครั้ง
            for _ in range(3):
                # สร้าง hitbox โจมตีระยะประชิด
                attack_rect = pygame.Rect(self.rect.centerx + (self.rect.width // 2 * direction), self.rect.y, 70, self.rect.height)
                # ตรวจสอบการชนกับเป้าหมาย (ต้องเข้าถึง fighter_1, fighter_2 จาก main)
                # เนื่องจากเราไม่สามารถเข้าถึง fighter_1, fighter_2 ได้โดยตรงจากที่นี่
                # เราจะให้ท่านี้สร้าง Projectile ที่มีระยะสั้นและหายไปเร็วแทน
                projectile = Projectile(attack_rect.centerx, attack_rect.centery, direction, self.color, self.player, self.special_move_damage)
                projectile.speed = 30 # เคลื่อนที่เร็วมาก
                projectile.lifetime = 10 # หายไปเร็ว
                projectile_group.add(projectile)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Boxer(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 160

            # ท่าพิเศษ: หมัดตรง (สร้าง Projectile ที่เคลื่อนที่ช้าแต่แรง)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(self.rect.centerx + (self.rect.width // 2 * direction), 
                                    self.rect.centery, direction, self.color, self.player, self.special_move_damage * 1.2) # แรงขึ้น
            projectile.speed = 10 # ช้าลง
            projectile.image = pygame.Surface([40, 20]) # หมัดขนาดใหญ่
            projectile.image.fill(self.color)
            projectile_group.add(projectile)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

character_classes = {
    "นักรบ": Warrior,
    "จอมเวทย์": Mage,
    "นินจา": Ninja,
    "อัศวิน": Knight,
    "มือปืน": Gunner,
    "หุ่นยนต์": Robot,
    "ซามูไร": Samurai,
    "นักมวย": Boxer
}




class ToeyChill(Fighter):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 240
            direction = 1 if self.player == 1 else -1
            explosion_radius = 150
            explosion_damage = self.special_move_damage
            explosion_wave = Projectile(self.rect.centerx, self.rect.centery, direction, (255, 255, 0), self.player, explosion_damage)
            explosion_wave.image = pygame.Surface([explosion_radius * 2, explosion_radius * 2], pygame.SRCALPHA)
            pygame.draw.circle(explosion_wave.image, (255, 255, 0, 100), (explosion_radius, explosion_radius), explosion_radius)
            explosion_wave.rect = explosion_wave.image.get_rect(center=(self.rect.centerx, self.rect.centery))
            explosion_wave.speed = 0
            explosion_wave.lifetime = 30
            projectile_group.add(explosion_wave)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class KamphanBoy(Fighter):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 300
            direction = 1 if self.player == 1 else -1
            target_x = self.rect.centerx + (300 * direction)
            target_y = SCREEN_HEIGHT - 110
            meteor_ball = Projectile(self.rect.centerx, self.rect.centery, direction, (255, 100, 0), self.player, self.special_move_damage)
            meteor_ball.image = pygame.Surface([40, 40], pygame.SRCALPHA)
            pygame.draw.circle(meteor_ball.image, (255, 100, 0, 200), (20, 20), 20)
            meteor_ball.rect = meteor_ball.image.get_rect(center=(self.rect.centerx, self.rect.centery))
            meteor_ball.speed = 15
            meteor_ball.lifetime = 60
            meteor_ball.is_falling = False
            meteor_ball.target_pos = (target_x, target_y)
            projectile_group.add(meteor_ball)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Noi(Fighter):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 360
            direction = 1 if self.player == 1 else -1
            explosion_radius = 200
            explosion_damage = self.special_move_damage
            dinner_table = Projectile(self.rect.centerx, self.rect.centery - 50, direction, (139, 69, 19), self.player, explosion_damage)
            dinner_table.image = pygame.Surface([explosion_radius * 2, explosion_radius], pygame.SRCALPHA)
            pygame.draw.rect(dinner_table.image, (139, 69, 19, 200), (0, explosion_radius // 2, explosion_radius * 2, explosion_radius // 2))
            pygame.draw.rect(dinner_table.image, (100, 50, 10, 200), (explosion_radius // 4, explosion_radius // 2, 20, explosion_radius // 2))
            pygame.draw.rect(dinner_table.image, (100, 50, 10, 200), (explosion_radius * 2 - explosion_radius // 4 - 20, explosion_radius // 2, 20, explosion_radius // 2))
            dinner_table.rect = dinner_table.image.get_rect(center=(self.rect.centerx, self.rect.centery - 50))
            dinner_table.speed = 0
            dinner_table.lifetime = 60
            dinner_table.is_exploding = False
            projectile_group.add(dinner_table)
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class YindeeYujin(Fighter):
    def __init__(self, player, char_data, x, y):
        super().__init__(player, char_data, x, y)
        self.special_move_damage = char_data["special_move_damage"]
        self.special_move_name = char_data["special_move_name"]
        self.is_ultimate_form = False
        self.ultimate_duration = 0
        self.max_ultimate_duration = 300

    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 360
            self.is_ultimate_form = True
            self.ultimate_duration = self.max_ultimate_duration
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เข้าสู่ร่าง Ultimate! เหลือ {self.special_moves_count} ครั้ง")

    def update(self):
        super().update()
        if self.is_ultimate_form:
            self.ultimate_duration -= 1
            if self.ultimate_duration <= 0:
                self.is_ultimate_form = False
                print(f"{self.name} ออกจากร่าง Ultimate!")

            if self.ultimate_duration == self.max_ultimate_duration - 60:
                direction = 1 if self.player == 1 else -1
                target_x = self.rect.centerx + (400 * direction)
                target_y = SCREEN_HEIGHT - 110
                blazing_meteor = Projectile(self.rect.centerx, self.rect.centery, direction, (255, 69, 0), self.player, self.special_move_damage * 1.5)
                blazing_meteor.image = pygame.Surface([60, 60], pygame.SRCALPHA)
                pygame.draw.circle(blazing_meteor.image, (255, 69, 0, 200), (30, 30), 30)
                blazing_meteor.rect = blazing_meteor.image.get_rect(center=(self.rect.centerx, self.rect.centery))
                blazing_meteor.speed = 20
                blazing_meteor.lifetime = 90
                blazing_meteor.is_falling = False
                blazing_meteor.target_pos = (target_x, target_y)
                projectile_group.add(blazing_meteor)

character_classes.update({
    "Toey Chill": ToeyChill,
    "Kamphan Boy": KamphanBoy,
    "Noi": Noi,
    "Yindee Yujin": YindeeYujin
})


