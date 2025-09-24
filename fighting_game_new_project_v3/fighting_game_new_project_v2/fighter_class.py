import pygame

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
        # This will be overridden by specific character classes
        pass

    def move(self, screen_width, screen_height, fighter_1, fighter_2):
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
        if self.rect.bottom + dy > screen_height - 110:
            self.vel_y = 0
            self.jump = False
            dy = screen_height - 110 - self.rect.bottom

        # อัปเดตตำแหน่งของตัวละคร
        self.rect.x += dx
        self.rect.y += dy

    def draw(self, surface):
        """
        ฟังก์ชันสำหรับวาดตัวละครลงบนหน้าจอ
        """
        # วาดสี่เหลี่ยมแทนตัวละคร (ชั่วคราว)
        pygame.draw.rect(surface, self.color, self.rect)


