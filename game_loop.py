import pygame
import random
import constants as c
from dino import Dino
from road import Road
from cactus import Cactus
from cloud import Cloud
from text import Text

class game_loop():
  def __init__(self):
    self.screen = pygame.display.set_mode(c.SCREEN_SIZE)
    self.sprites = pygame.sprite.Group()
    self.bg = pygame.sprite.Group()
    self.obstacles = pygame.sprite.Group()
    self.texts = pygame.sprite.Group()
    self.highscore = 0
    self.score = 0
    
    self.reset()

  
  def reset(self):

    """ Reset Sprite Groups """
    
    self.sprites.empty()
    self.bg.empty()
    self.texts.empty()
    self.obstacles.empty()

    self.dino = Dino(self.obstacles)
    self.sprites.add(self.dino)
    
    for i in range(2):
      self.bg.add(Road(i))

    if self.score > self.highscore:
      self.highscore = self.score
    
    for m in range(11):
      self.texts.add(Text(m, self))

    """ Variables """
    
    c.VEL = c.START_VEL
    self.score = 0
    self.dead = False
    self.obstacle_counter = 0
    self.cloud_counter = 0
    self.initial = False
    self.obstacle_delay = random.random()+1
    self.cloud_delay = random.random()+2


  
  def update(self):
    
    """ Obstacle Spawning """
    
    self.obstacle_counter +=1
    time = self.obstacle_counter/(c.FPS)
  
    if self.initial and time >= self.obstacle_delay:
      self.obstacle_counter = 0
      self.obstacles.add(Cactus(self.dino))
      self.obstacle_delay = random.random()+1
    elif not self.initial and time >= 3:
      self.initial = True
      self.obstacle_counter = 0

    """ Cloud Spawning """
    
    self.cloud_counter +=1
    time = self.cloud_counter/(c.FPS)
  
    if self.initial and time >= self.cloud_delay:

      self.cloud_counter = 0
      self.bg.add(Cloud())
      self.cloud_delay = random.random()+1
    elif not self.initial and time >= 3:
      self.initial = True
      self.cloud_counter = 0


    """ Scoring """

    if not self.dead and pygame.time.get_ticks() >= self.score*100:
      self.score += 1

    if self.score >= 99999:
      c.VEL = 0
    
    
    """ Update and Draw """
    
    c.VEL += 0.001*c.VEL*(1-c.VEL/c.MAX_VEL)
    if c.VEL == 0:
      self.dead = True
      self.texts.add(Text(11,self))

    self.bg.update()
    self.sprites.update()
    self.obstacles.update()
    self.texts.update()
    self.screen.fill(c.WHITE)
    self.bg.draw(self.screen)
    self.obstacles.draw(self.screen)
    self.sprites.draw(self.screen)
    self.texts.draw(self.screen)
    
    pygame.display.flip()



    
    
      
      
      
      