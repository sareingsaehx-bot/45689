import pygame

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, color, owner_player_id, damage=20):
        super().__init__()
        self.image = pygame.Surface([20, 10])
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.owner_player_id = owner_player_id
        self.speed = 15
        self.damage = damage
        self.lifetime = 120  # กระสุนจะหายไปหลังจาก 2 วินาที

    def update(self):
        self.rect.x += (self.direction * self.speed)
        self.lifetime -= 1
        
        # ลบกระสุนเมื่อออกนอกจอหรือหมดอายุ
        if self.rect.left > 1000 or self.rect.right < 0 or self.lifetime <= 0:
            self.kill()

