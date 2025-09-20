import pygame
import constants as c
import random

class Cloud(pygame.sprite.Sprite):
  image = pygame.image.load("DinoGame/Cloud.png")
  def __init__(self):
    super().__init__()
    self.rect = self.image.get_rect()
    self.x = c.SCREEN_SIZE[0]
    self.rect.x = self.x
    self.rect.y = random.randint(50, int(c.GROUND-100))

  def update(self):
    self.x -= c.VEL/2
    self.rect.x = round(self.x)
    