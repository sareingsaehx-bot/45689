import pygame
from projectile import Projectile
from helper_character import HelperCharacter

# Import main components (will be available when imported from main.py)
try:
    from main import Fighter, projectile_group, helper_character_group, SCREEN_HEIGHT
except ImportError:
    # Fallback for when imported independently
    Fighter = None
    projectile_group = None
    helper_character_group = None
    SCREEN_HEIGHT = 600

class Warrior:
    def __init__(self, player, char_data, x, y):
        # Initialize as Fighter with character data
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
        self.special_moves_count = 3
        self.special_attack_cooldown = 0

    def attack(self, target):
        if self.attack_cooldown == 0:
            self.attacking = True
            self.attack_cooldown = 30
            
            if self.player == 1:
                attack_rect = pygame.Rect(self.rect.right, self.rect.y, 50, self.rect.height)
            else:
                attack_rect = pygame.Rect(self.rect.left - 50, self.rect.y, 50, self.rect.height)
            
            if attack_rect.colliderect(target.rect):
                target.health -= self.attack_damage
                print(f"{target.name} ถูกโจมตี! พลังชีวิตเหลือ: {target.health}")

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
            
            # ท่าพิเศษ: พุ่งทะลวง (สร้าง Projectile ที่เคลื่อนที่เร็ว)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(
                self.rect.centerx + (self.rect.width // 2 * direction), 
                self.rect.centery, 
                direction, 
                self.color, 
                self.player, 
                self.special_move_damage
            )
            projectile.speed = 25  # พุ่งเร็วขึ้น
            
            # Add to global projectile group if available
            if 'projectile_group' in globals() and projectile_group:
                projectile_group.add(projectile)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

    def move(self, screen_width, screen_height, target):
        SPEED = 10
        GRAVITY = 2
        dx = 0
        dy = 0

        key = pygame.key.get_pressed()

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

        self.vel_y += GRAVITY
        dy += self.vel_y

        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > screen_width:
            dx = screen_width - self.rect.right
        
        if self.rect.bottom + dy > SCREEN_HEIGHT - 110:
            self.vel_y = 0
            self.jump = False
            dy = SCREEN_HEIGHT - 110 - self.rect.bottom

        self.rect.x += dx
        self.rect.y += dy

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        
        # วาดชื่อตัวละครเหนือหัว
        name_text = pygame.font.Font(None, 24).render(self.name, True, (255, 255, 255))
        name_rect = name_text.get_rect(center=(self.rect.centerx, self.rect.top - 10))
        surface.blit(name_text, name_rect)

# สร้างคลาสอื่นๆ โดยสืบทอดจาก Warrior
class Mage(Warrior):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 180
            
            # ท่าพิเศษ: ลูกไฟ (สร้าง Projectile ที่มีขนาดใหญ่ขึ้น)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(
                self.rect.centerx + (self.rect.width // 2 * direction), 
                self.rect.centery, 
                direction, 
                self.color, 
                self.player, 
                self.special_move_damage
            )
            projectile.image = pygame.Surface([30, 30])  # ลูกไฟขนาดใหญ่
            projectile.image.fill(self.color)
            
            if 'projectile_group' in globals() and projectile_group:
                projectile_group.add(projectile)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Ninja(Warrior):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 180

            # ท่าพิเศษ: ดาวกระจาย (สร้าง Projectile หลายอัน)
            direction = 1 if self.player == 1 else -1
            for i in range(3):
                projectile = Projectile(
                    self.rect.centerx + (self.rect.width // 2 * direction), 
                    self.rect.centery - 20 + (i * 20), 
                    direction, 
                    self.color, 
                    self.player, 
                    self.special_move_damage
                )
                if 'projectile_group' in globals() and projectile_group:
                    projectile_group.add(projectile)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Knight(Warrior):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 240

            # ท่าพิเศษ: โล่สะท้อน (สร้าง HelperCharacter ที่บล็อกการโจมตีชั่วคราว)
            direction = 1 if self.player == 1 else -1
            helper_x = self.rect.centerx + (50 * direction)
            helper_y = SCREEN_HEIGHT - 110 - 100
            helper = HelperCharacter(helper_x, helper_y, direction, self.player, self.color, self.special_move_damage)
            helper.lifetime = 120  # อยู่ได้นานขึ้น
            helper.image = pygame.Surface([80, 120])  # โล่ขนาดใหญ่
            helper.image.fill((150, 150, 150))  # สีเทาสำหรับโล่
            
            if 'helper_character_group' in globals() and helper_character_group:
                helper_character_group.add(helper)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Gunner(Warrior):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 120

            # ท่าพิเศษ: ยิงรัว (สร้าง Projectile ที่ยิงต่อเนื่อง)
            direction = 1 if self.player == 1 else -1
            for i in range(5):
                projectile = Projectile(
                    self.rect.centerx + (self.rect.width // 2 * direction) + (i * 10 * direction), 
                    self.rect.centery, 
                    direction, 
                    self.color, 
                    self.player, 
                    self.special_move_damage
                )
                projectile.speed = 20
                if 'projectile_group' in globals() and projectile_group:
                    projectile_group.add(projectile)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Robot(Warrior):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 200

            # ท่าพิเศษ: เลเซอร์ (สร้าง Projectile ที่กว้างและแรง)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(
                self.rect.centerx + (self.rect.width // 2 * direction), 
                self.rect.centery, 
                direction, 
                self.color, 
                self.player, 
                int(self.special_move_damage * 1.5)  # แรงขึ้น
            )
            projectile.image = pygame.Surface([50, 20])  # เลเซอร์กว้าง
            projectile.image.fill(self.color)
            
            if 'projectile_group' in globals() and projectile_group:
                projectile_group.add(projectile)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Samurai(Warrior):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 150

            # ท่าพิเศษ: ฟันดาบเร็ว (โจมตีระยะประชิดหลายครั้ง)
            direction = 1 if self.player == 1 else -1
            for _ in range(3):
                projectile = Projectile(
                    self.rect.centerx + (self.rect.width // 2 * direction), 
                    self.rect.centery, 
                    direction, 
                    self.color, 
                    self.player, 
                    self.special_move_damage
                )
                projectile.speed = 30  # เคลื่อนที่เร็วมาก
                projectile.lifetime = 10  # หายไปเร็ว
                
                if 'projectile_group' in globals() and projectile_group:
                    projectile_group.add(projectile)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

class Boxer(Warrior):
    def special_attack(self):
        if self.special_moves_count > 0 and self.special_attack_cooldown == 0:
            self.special_moves_count -= 1
            self.special_attack_cooldown = 160

            # ท่าพิเศษ: หมัดตรง (สร้าง Projectile ที่เคลื่อนที่ช้าแต่แรง)
            direction = 1 if self.player == 1 else -1
            projectile = Projectile(
                self.rect.centerx + (self.rect.width // 2 * direction), 
                self.rect.centery, 
                direction, 
                self.color, 
                self.player, 
                int(self.special_move_damage * 1.2)  # แรงขึ้น
            )
            projectile.speed = 10  # ช้าลง
            projectile.image = pygame.Surface([40, 20])  # หมัดขนาดใหญ่
            projectile.image.fill(self.color)
            
            if 'projectile_group' in globals() and projectile_group:
                projectile_group.add(projectile)
            
            print(f"{self.name} ใช้ท่า {self.special_move_name}! เหลือ {self.special_moves_count} ครั้ง")

# Dictionary mapping character names to classes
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

