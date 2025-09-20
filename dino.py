import pygame
import constants as c

class Dino(pygame.sprite.Sprite):
  dinoimgs = [pygame.image.load("DinoGame/Dino_Character/Dino_Idle.png"),pygame.image.load("DinoGame/Dino_Character/Dino_Run1.png"),pygame.image.load("DinoGame/Dino_Character/Dino_Run2.png"),pygame.image.load("DinoGame/Dino_Character/Dino_Duck1.png"),pygame.image.load("DinoGame/Dino_Character/Dino_Duck2.png"),pygame.image.load("DinoGame/Dino_Character/Dino_Dead.png")]
  def __init__(self, coll_group):
    super().__init__()

    #STANDING IS 40x43
    #DUCKING IS 55x26
    self.image = self.dinoimgs[1]
    self.image.set_colorkey(c.WHITE)
    self.rect = self.image.get_rect()
    self.mask = pygame.mask.from_surface(self.image)

    self.xpos = 20
    self.ypos = 50
    self.rect.bottomleft = (self.xpos,self.ypos)
    
    self.yvel = 0
    self.gravity = 0.5
    self.airborn = False
    self.ducking = False
    self.animation_counter = 0
    self.step = 0
    self.ground = c.GROUND
    self.coll_group = coll_group
    self.dead = False
          
    
  def animation(self):
    if self.animation_counter >=c.ANIMATION_FREQUENCY*2:
      self.animation_counter = 0
    if self.animation_counter == 0:
      self.step = 0
    elif self.animation_counter == c.ANIMATION_FREQUENCY:
      self.step = 1
    
    
    if self.airborn:
      self.image = self.dinoimgs[0]
      
    elif self.ducking:
      size = self.dinoimgs[3].get_size()
      if self.rect.size != size:
        self.rect.size = size

      
      if self.step == 0:
        self.image = self.dinoimgs[3]
      elif self.step == 1:
        self.image = self.dinoimgs[4]


      
    else:
      size = self.dinoimgs[0].get_size()
      if self.rect.size != size:
        self.rect.size = size

        
      if self.step == 0:
        self.image = self.dinoimgs[1]
      elif self.step == 1:
        self.image = self.dinoimgs[2]

    self.animation_counter +=1
    self.image.set_colorkey(c.WHITE)
  
  def controls(self):
    keys = pygame.key.get_pressed()
    
    #jump
    if not self.ducking and not self.airborn and (keys[pygame.K_SPACE] or keys[pygame.K_UP]):
      self.yvel = -c.JUMP_VEL
      
      
    #duck
    elif not self.airborn and keys[pygame.K_DOWN]:
      self.ducking = True
      


    elif self.airborn and keys[pygame.K_DOWN]:
      self.yvel += c.ACCELERATED_FALL
      


    else:
      self.ducking = False

    
  def physics(self):
    self.yvel += self.gravity
    if self.ypos >= self.ground:
      self.ypos = self.ground
      self.airborn = False
      if self.yvel > 0:
        self.yvel = 0
    else:
      self.airborn = True
    self.ypos += self.yvel
    self.rect.bottomleft = (self.xpos,round(self.ypos))

  def collide(self):
    if c.VEL == 0:#pygame.sprite.spritecollideany(self,self.coll_group) != None:
      self.dead = True
      self.image = self.dinoimgs[5]
      self.image.set_colorkey(c.WHITE)
      c.VEL = 0

  def update(self):
    self.collide()
    if not self.dead:
      self.controls()
      self.animation()
      self.physics()
    
    
    
    
    