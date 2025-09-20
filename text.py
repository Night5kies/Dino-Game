import pygame
import constants as c


class Text(pygame.sprite.Sprite):
  def __init__(self, order, game): #ORDER: [0 = High Score Label, 1-5 = High Score, 6-10 = Score, 11 = Game Over, ] 
    super().__init__()
    self.game = game
    self.highscore = self.game.highscore
    self.order = order
    self.changingscore = False
    if self.order >= 6 and self.order <= 10:
      self.changingscore = True

    
    """ Game Over """
    
    if self.order == 11:
      self.image = pygame.image.load("DinoGame/Text/GameOver.png")
      self.image.set_colorkey(c.WHITE)
      self.rect = self.image.get_rect()
      self.rect.center = (c.SCREEN_SIZE[0]/2,c.SCREEN_SIZE[1]/2)
    
      """ High Score Label"""

    elif self.order == 0:
      self.image = pygame.image.load("DinoGame/Text/Hi.png")
      self.image.set_colorkey(c.WHITE)
      self.rect = self.image.get_rect()
      self.rect.y = 0
      self.rect.x = c.SCREEN_SIZE[0] - c.NUMBER_WIDTH*14 - self.rect.width #Numers have a width of 18 pixels

      """ High Score"""
    
    elif self.order >= 1 and self.order <= 5:
      count = 5 - len(str(self.highscore))
      if self.order <= count:
        num = "0"
      else:
        num = str(self.highscore)[self.order - count - 1]
      self.image = pygame.image.load("DinoGame/Text/" + num + ".png")
      self.image.set_colorkey(c.WHITE)
      self.rect = self.image.get_rect()
      self.rect.y = 0
      self.rect.x = c.SCREEN_SIZE[0] - c.NUMBER_WIDTH*(14-self.order)

      """ Score """

    elif self.changingscore:
      self.image = pygame.image.load("DinoGame/Text/0.png")
      self.image.set_colorkey(c.WHITE)
      self.rect = self.image.get_rect()
      self.rect.y = 0
      self.rect.x = c.SCREEN_SIZE[0] - c.NUMBER_WIDTH*(13-self.order)


  def update(self):
    if self.changingscore:
      score = self.game.score
      count = 5 - len(str(score))
      if self.order - 5 <= count:
        num = "0"
      else:
        num = str(score)[self.order - 5 - count - 1]

      self.image = pygame.image.load("DinoGame/Text/" + num + ".png")
      self.image.set_colorkey(c.WHITE)