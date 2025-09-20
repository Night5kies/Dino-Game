import pygame
import random
import constants as c
import glob

class Cactus(pygame.sprite.Sprite):
  image_list = []
  for filename in glob.glob('DinoGame/Cacti/SmallCacti/*.png'): 
    im=pygame.image.load(filename)
    image_list.append(im)
  for filename in glob.glob('DinoGame/Cacti/BigCacti/*.png'): 
    im=pygame.image.load(filename)
    image_list.append(im)
  def __init__(self, dino):
    super().__init__()
    
    
    self.image = self.image_list[random.randint(0,len(self.image_list)-1)]
    self.mask = pygame.mask.from_surface(self.image)
    self.rect = self.image.get_rect()
    self.image.set_colorkey(c.WHITE)
    self.x = c.SCREEN_SIZE[0]
    self.rect.x = self.x
    self.rect.y = c.GROUND-self.rect.height

    self.dino = dino

  def update(self):
    if self.mask.overlap(self.dino.mask,(self.dino.rect.x-self.rect.x,self.dino.rect.y-self.rect.y)):
      c.VEL = 0
      
    self.x -= c.VEL
    if self.x <= 0-self.rect.width:
      self.kill()
    self.rect.x = round(self.x)