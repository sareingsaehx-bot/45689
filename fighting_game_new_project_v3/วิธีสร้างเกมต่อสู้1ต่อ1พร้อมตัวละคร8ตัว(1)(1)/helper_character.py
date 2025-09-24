import pygame
from projectile import Projectile

class HelperCharacter(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, owner_player_id, color):
        super().__init__()
        self.image = pygame.Surface([60, 100]) # ขนาดของตัวละครเสริม (ชั่วคราว)
        self.image.fill(color) # สีของตัวละครเสริม
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.owner_player_id = owner_player_id # ID ของผู้เล่นที่เรียกตัวละครนี้
        self.lifetime = 60 # ตัวละครเสริมจะอยู่บนจอ 1 วินาที (60 เฟรม)
        self.has_attacked = False # ตรวจสอบว่าโจมตีไปแล้วหรือยัง
        self.projectile_color = color # สีของกระสุนที่ตัวเสริมจะยิง

    def update(self):
        self.lifetime -= 1
        if self.lifetime <= 0:
            self.kill() # ลบตัวละครเสริมเมื่อหมดอายุ
        
        # ให้ตัวละครเสริมยิงกระสุนเมื่อปรากฏตัวครั้งแรก
        if not self.has_attacked and self.lifetime == 50: # ยิงหลังจากปรากฏตัวเล็กน้อย
            self.fire_projectile()
            self.has_attacked = True

    def fire_projectile(self):
        # สร้างกระสุนพลังงานจากตำแหน่งของตัวละครเสริม
        projectile = Projectile(self.rect.centerx, self.rect.centery, self.direction, self.projectile_color, self.owner_player_id)

        # ต้องเพิ่ม projectile เข้าไปในกลุ่ม projectile_group ใน main.py
        # แต่ตอนนี้เรายังเข้าถึง projectile_group โดยตรงไม่ได้ จะแก้ใน main.py ทีหลัง
        return projectile




    def draw(self, surface):
        pygame.draw.rect(surface, self.image.get_at((0,0)), self.rect) # วาดสี่เหลี่ยมแทนตัวละครเสริม

