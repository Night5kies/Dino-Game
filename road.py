import pygame
import constants as c

class Road(pygame.sprite.Sprite):
  image = pygame.image.load("DinoGame/Road.png")
  def __init__(self, order):
    super().__init__()
    self.image.set_colorkey(c.WHITE)
    self.rect = self.image.get_rect()
    self.x = c.SCREEN_SIZE[0] + self.rect.width*order
    self.rect.x = self.x
    self.rect.y = c.GROUND-self.rect.height/2
    
    
    
  def update(self):
    self.x -= c.VEL
    if self.x <= 0-self.rect.width:
      self.x = self.x+self.rect.width*c.ROADS
    self.rect.x = round(self.x)
    
      