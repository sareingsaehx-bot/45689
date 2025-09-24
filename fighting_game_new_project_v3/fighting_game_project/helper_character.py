import pygame
from projectile import Projectile

class HelperCharacter(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, owner_player_id, color, damage=20):
        super().__init__()
        self.image = pygame.Surface([60, 100])
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.owner_player_id = owner_player_id
        self.lifetime = 60
        self.has_attacked = False
        self.projectile_color = color
        self.damage = damage

    def update(self):
        self.lifetime -= 1
        if self.lifetime <= 0:
            self.kill()

    def fire_projectile(self):
        # สร้างกระสุนพลังงานจากตำแหน่งของตัวละครเสริม
        projectile = Projectile(
            self.rect.centerx, 
            self.rect.centery, 
            self.direction, 
            self.projectile_color, 
            self.owner_player_id,
            self.damage
        )
        return projectile

    def draw(self, surface):
        pygame.draw.rect(surface, self.image.get_at((0,0)), self.rect)

