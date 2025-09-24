import pygame
from main import Fighter, projectile_group, helper_character_group, SCREEN_HEIGHT
from projectile import Projectile
from helper_character import HelperCharacter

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

