import pygame
import constants as c
from game_loop import game_loop


pygame.init()
clock = pygame.time.Clock()
game = game_loop()


keepGoing = True
while keepGoing:
  for event in pygame.event.get():  
    if event.type == pygame.QUIT:  
      keepGoing = False
    if game.dead and event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE or event.key == pygame.K_UP or event.key == pygame.K_DOWN:
          game.reset()
  
  if not game.dead:
    game.update()
  clock.tick(c.FPS)
  
  

#OLD MAIN WITH NO GAME_LOOP CLASS FILE
"""
sprites = pygame.sprite.Group()
bg = pygame.sprite.Group()
obstacles = pygame.sprite.Group()
texts = pygame.sprite.Group()

dino = Dino(obstacles)
sprites.add(dino)
for i in range(2):
  bg.add(Road(i))

score = 0
highscore = 0
def scoring(score):
  score += 1
  
  
  
obstacle_counter = 0
cloud_counter = 0
initial = False
obstacle_delay = random.random()+1
cloud_delay = random.random()+2


dead = False

GameLoop = True
while GameLoop:
  for event in pygame.event.get():
        if event.type == pygame.QUIT:
            GameLoop = False
  
  if not dead:
    pygame.time.set_timer(score, 100)
    fps = clock.get_fps()
      
    obstacle_counter +=1
    time = obstacle_counter/(fps if fps != 0 else c.FPS)
  
    if initial and time >= obstacle_delay:
      print("CACTUS")
      obstacle_counter = 0
      obstacles.add(Cactus(dino))
      delay = random.random()+1
    elif not initial and time >= 3:
      initial = True
      obstacle_counter = 0
  
    cloud_counter +=1
    time = cloud_counter/(fps if fps != 0 else c.FPS)
  
    if initial and time >= cloud_delay:

      cloud_counter = 0
      bg.add(Cloud())
      delay = random.random()+1
    elif not initial and time >= 3:
      initial = True
      cloud_counter = 0
    
    c.VEL += 0.001*c.VEL*(1-c.VEL/c.MAX_VEL)
    if c.VEL == 0:
      dead = True
      print("dead")

    bg.update()
    sprites.update()
    obstacles.update()
    texts.update()
    screen.fill(c.WHITE)
    bg.draw(screen)
    obstacles.draw(screen)
    sprites.draw(screen)
    texts.draw(screen)
    
    clock.tick(c.FPS)
    pygame.display.flip()

  else:
    texts.add(Text("GameOver", (c.SCREEN_SIZE[0]/2 ,c.SCREEN_SIZE[1]/2)))
    texts.update()
    texts.draw(screen)
    pygame.display.flip()"""
    