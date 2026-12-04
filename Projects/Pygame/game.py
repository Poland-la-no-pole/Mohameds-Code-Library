import pygame
import sys

from Scripts.entities import *
from Scripts.tilemap import *
from Scripts.util import *
from Scripts.clouds import *
class Game:
    def __init__(self):
        pygame.init() #initialize all imported pygame modules. is needed to actually use any of pygames stuff


        pygame.display.set_caption("n") # name of the window
        self.screen = pygame.display.set_mode((800, 800))#sets up the window / scren to display our game

        self.display = pygame.Surface((400, 400))

        self.clock = pygame.time.Clock() # creates the object to track time

        self.player_one_movementy = [False, False]
        self.player_one_movementx = [False, False]

        self.player = PhysicsEntity(self, "player", (50, 50,), (8, 15))

        self.tilemap = Tilemap(self)

        

        self.assets = {
            "player": load_image("data/images/entities/player.png"), #random/heart.png
            "player/idle": Animation(load_images("data/images/entities/player/idle"), img_dur=6),
            "player/run": Animation(load_images("data/images/entities/player/run"), img_dur=4),
            "player/jump": Animation(load_images("data/images/entities/player/jump"), img_dur=6),
            "player/slide": Animation(load_images("data/images/entities/player/slide"), img_dur=6),
            "player/wall_slide": Animation(load_images("data/images/entities/player/wall_slide"), img_dur=6),

            "decor": load_images("data/images/tiles/decor"),
            "large_decor": load_images("data/images/tiles/large_decor"),
            "grass": load_images("data/images/tiles/grass"),
            "stone": load_images("data/images/tiles/stone"),
            "clouds": load_images("data/images/clouds"),
            "background": load_image("data/images/background.png"),}

        self.clouds_speed = 1.005
        self.made_in_heaven = False
        self.za_warudo = False
        self.bites_the_dust = False

        self.clouds = Clouds(self.assets["clouds"], speed=self.clouds_speed)

        self.scroll = [0, 0]


    def run(self):
        while True:
            #self.display.fill((0, 200, 200)) #sets the background to the color in there. rgb
            if self.za_warudo:
                self.oldspeed = self.clouds.speed_multiplier
                self.clouds.speed = 0

            else:
                if self.made_in_heaven and self.bites_the_dust:
                    pass

                elif self.made_in_heaven:
                    self.clouds.speed_multiplier += .05

                elif self.bites_the_dust:
                    self.clouds.speed_multiplier -= .05

                else:
                    self.clouds.speed_multiplier += (1.0 - self.clouds.speed_multiplier) * 0.01



            self.display.blit(pygame.transform.scale(self.assets["background"], (400, 400)), (0, 0))

            self.scroll[0] += (self.player.rect().centerx - self.display.get_width() / 2 - self.scroll[0])
            self.scroll[1] += (self.player.rect().centery - self.display.get_height() / 2 - self.scroll[1])

            self.clouds.update()
            self.clouds.render(self.display, offset=self.scroll)

            self.tilemap.render(self.display, offset=self.scroll)

            
            self.player.render(self.display, offset=self.scroll)
            self.player.update(self.tilemap, ((self.player_one_movementx[1] - self.player_one_movementx[0]) * 2, 0))#(self.player_one_movementy[1] - self.player_one_movementy[0]) * 2)

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()))
            if self.tilemap.physics_rects_around(self.player.pos):
                #print(self.tilemap.physics_rects_around(self.player.pos))
                pass
    

            for event in pygame.event.get():#how pygame registers events and such
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:# checks if the event type is pressing a key down
                    if event.key == pygame.K_w:
                        self.player.velocity[1] = -30
                    #    self.player_one_movementy[0] = True
                    #if event.key == pygame.K_s:
                    #    self.player_one_movementy[1] = True
                    if event.key == pygame.K_d:
                        self.player_one_movementx[1] = True
                    if event.key == pygame.K_a:
                        self.player_one_movementx[0] = True
                    if event.key == pygame.K_r:
                        self.made_in_heaven = not self.made_in_heaven
                        self.bites_the_dust = False
                        print("made in heaven")
                    if event.key == pygame.K_t:
                        self.za_warudo = not self.za_warudo
                        print("za wardo")
                    if event.key == pygame.K_e:
                        self.bites_the_dust = not self.bites_the_dust
                        self.made_in_heaven = False
                        print("bites the dust")

                if event.type == pygame.KEYUP:# checks if the event type is releasing a key
                    #if event.key == pygame.K_w:
                    #    self.player_one_movementy[0] = False
                    #if event.key == pygame.K_s:
                    #    self.player_one_movementy[1] = False
                    if event.key == pygame.K_d:
                        self.player_one_movementx[1] = False
                    if event.key == pygame.K_a:
                        self.player_one_movementx[0] = False

            pygame.display.update()
            self.clock.tick(60)

Game().run()