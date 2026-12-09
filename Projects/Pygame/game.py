import pygame
import PyInstaller
import pygame_gui
import pytweening 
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

        self.player_one_movement_y = [False, False]
        self.player_one_movement_x = [False, False]


        self.tilemap = Tilemap(self)

        for i in range(500):
            self.tilemap.tilemap[str(-251 + i) + ";10"] = {"type": "grass", "variant": 1, "pos": (-251 + i, 10)}
            for t in range(20):
                self.tilemap.tilemap[str(-251 + i) + ";" + str(11 + t)] = {"type": "grass", "variant": 8, "pos": (-251 + i, 11 + t)}

        self.assets = {
            "player": load_image("entities/player.png"), #random/heart.png
            "player/idle": Animation(load_images("entities/player/idle"), img_dur=6),
            "player/run": Animation(load_images("entities/player/run"), img_dur=4),
            "player/jump": Animation(load_images("entities/player/jump"), img_dur=6),
            "player/slide": Animation(load_images("entities/player/slide"), img_dur=6),
            "player/wall_slide": Animation(load_images("entities/player/wall_slide"), img_dur=6),
            "enemy/idle": Animation(load_images("entities/enemy/idle"), img_dur=6),
            "enemy/run": Animation(load_images("entities/enemy/run"), img_dur=6),

            "decor": load_images("tiles/decor"),
            "large_decor": load_images("tiles/large_decor"),
            "grass": load_images("tiles/grass"),
            "stone": load_images("tiles/stone"),
            "clouds": load_images("clouds"),
            "background": load_image("background.png"),}

        self.clouds_speed = .3

        self.clouds = Clouds(self.assets["clouds"], speed=self.clouds_speed)

        self.player = Player(self, "player", (50, 50,), (8, 16))
        self.enemy = Enemy(self, "enemy", (100, 50,), (8, 16))


        self.scroll = [0, 0]

    def run(self):
        while True:
            if self.player.logic == "Physics":
                if pygame.key.get_pressed()[pygame.K_w]:
                    self.player.jump()
            for event in pygame.event.get():#how pygame registers events and such
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:# checks if the event type is pressing a key down
                    if self.player.logic == "Top_Down":
                        if event.key == pygame.K_w:
                            self.player_one_movement_y[0] = True
                        if event.key == pygame.K_s:
                            self.player_one_movement_y[1] = True
                    if event.key == pygame.K_d:
                        self.player_one_movement_x[1] = True
                    if event.key == pygame.K_a:
                        self.player_one_movement_x[0] = True

                if event.type == pygame.KEYUP:# checks if the event type is releasing a key
                    if self.player.logic == "Top_Down":
                        if event.key == pygame.K_w:
                            self.player_one_movement_y[0] = False
                        if event.key == pygame.K_s:
                            self.player_one_movement_y[1] = False
                    if event.key == pygame.K_d:
                        self.player_one_movement_x[1] = False
                    if event.key == pygame.K_a:
                        self.player_one_movement_x[0] = False


            #self.display.fill((0, 200, 200)) #sets the background to the color in there. rgb

            self.display.blit(pygame.transform.scale(self.assets["background"], (400, 400)), (0, 0))

            self.scroll[0] += (self.player.rect().centerx - self.display.get_width() / 2 - self.scroll[0])
            self.scroll[1] += (self.player.rect().centery - self.display.get_height() / 2 - self.scroll[1])

            self.clouds.update()
            self.player.update(self.tilemap, ((self.player_one_movement_x[1] - self.player_one_movement_x[0]) * 3, (self.player_one_movement_y[1] - self.player_one_movement_y[0]) * 2))#(self.player_one_movement_y[1] - self.player_one_movement_y[0]) * 2)

            self.enemy.update(self.tilemap)

            self.clouds.render(self.display, offset=self.scroll)
            self.tilemap.render(self.display, offset=self.scroll)
            self.player.render(self.display, offset=self.scroll)
            self.enemy.render(self.display, offset=self.scroll)

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()))
            if self.tilemap.physics_rects_around(self.player.pos):
                #print(self.tilemap.physics_rects_around(self.player.pos))
                pass

            pygame.display.update()
            self.clock.tick(60)

Game().run()