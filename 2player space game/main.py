import pygame
import random

HEIGHT = 800
WIDTH = 1000

pygame.init()

screen = pygame.display.set_mode((WIDTH,HEIGHT))
is_running = True

red_player_control = {"up":pygame.K_w,"down":pygame.K_s,"left":pygame.K_a,"right":pygame.K_d}
blue_player_control = {"up":pygame.K_UP,"down":pygame.K_DOWN,"left":pygame.K_LEFT,"right":pygame.K_RIGHT} 

astroid_frequency = random.randint(500,1200)
last_astroid = pygame.time.get_ticks() - astroid_frequency

font = pygame.font.Font("fonts/Manufacturing_Consent/ManufacturingConsent-Regular.ttf",40)


class Ship(pygame.sprite.Sprite):
    def __init__(self,x,y,controls,ship_color):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.control = controls
        if ship_color == "red":
            self.image = pygame.image.load("image/red_ship.png")
        else:
            self.image = pygame.image.load("image/blue_ship.png")
        self.rect = self.image.get_rect(center = (self.x,self.y))
        self.speed = 3

    def update(self,keys):
        if keys[self.control["up"]] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[self.control["down"]] and self.rect.bottom < HEIGHT:
            self.rect.y += self.speed
        if keys[self.control["left"]] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[self.control["right"]] and self.rect.right < WIDTH:
            self.rect.x += self.speed
    
class Astroid(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("image/astroid.png")
        self.image = pygame.transform.scale(self.image,(80,114))
        self.x = x
        self.y = y
        self.rect = self.image.get_rect(center = (self.x,self.y))
        
        
    def update(self):
        self.rect.x -= random.randint(2,6)



#creating the red ship object
red_ship = Ship(100,100,red_player_control,"red")
blue_ship = Ship(100,HEIGHT - 100,blue_player_control,"blue")
player_group = pygame.sprite.Group(red_ship,blue_ship)
astroid_group = pygame.sprite.Group()


bg = pygame.image.load("image/backround.jpeg")

def game_over():
    if pygame.sprite.groupcollide(red_ship,astroid_group):
        red_loose = True
    if red_loose == True:
        text1 = "red looses",True,(0,0,255)
    if pygame.sprite.groupcollide(blue_ship,astroid_group):
        blue_loose = True
    if blue_loose == True:
        text2 = "blue looses",True,(255,0,0)







while is_running == True:

    
    
    screen.blit(bg,(0,0))
    player_group.draw(screen)
    astroid_group.draw(screen)
    #getting all the keys pressed on a keyboard
    keys = pygame.key.get_pressed()
    red_ship.update(keys)
    blue_ship.update(keys)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False
    pygame.display.update()

    time_now = pygame.time.get_ticks()
    if time_now - last_astroid > astroid_frequency:
        y_position = random.randint(50,HEIGHT - 50)
        y_position2 = random.randint(50,HEIGHT - 50)
        y_position3 = random.randint(50,HEIGHT - 50)
        astroid1 = Astroid(WIDTH,y_position)
        astroid2 = Astroid(WIDTH,y_position2)
        astroid3 = Astroid(WIDTH,y_position3)
        last_astroid = time_now
        astroid_group.add(astroid1)
        astroid_group.add(astroid2)
        astroid_group.add(astroid3)

    astroid_group.update()


pygame.quit()