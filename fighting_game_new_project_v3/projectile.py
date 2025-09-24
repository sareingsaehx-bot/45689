import pygame

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, color, owner_player_id):
        super().__init__()
        self.image = pygame.Surface([20, 10]) # ขนาดของกระสุนพลังงาน
        self.image.fill(color) # สีของกระสุนพลังงาน
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction # ทิศทาง (1 สำหรับขวา, -1 สำหรับซ้าย)
        self.owner_player_id = owner_player_id # ระบุว่ากระสุนนี้มาจากผู้เล่นคนไหน
        self.speed = 15
        self.damage = 20 # ความเสียหายของท่าไม้ตาย

    def update(self):
        self.rect.x += (self.direction * self.speed)
        # ลบกระสุนเมื่อออกนอกจอ
        if self.rect.left > 1000 or self.rect.right < 0:
            self.kill() # ลบ sprite ออกจากกลุ่ม

