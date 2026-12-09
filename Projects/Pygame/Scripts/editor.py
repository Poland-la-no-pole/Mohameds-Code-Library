import pygame
import sys

from tilemap import *
from util import *

RENDER_SCALE = 2.0



class Editor:
    def __init__(self):
        pygame.init() #initialize all imported pygame modules. is needed to actually use any of pygames stuff

        pygame.display.set_caption("editor") # name of the window
        self.screen = pygame.display.set_mode((800, 800))#sets up the window / scren to display our game


        self.zoom = 1
        self.display = pygame.Surface((400 // self.zoom, 400 // self.zoom))

        self.clock = pygame.time.Clock() # creates the object to track time

        self.tilemap = Tilemap(self)

        self.assets = {
            "decor": load_images("tiles/decor"),
            "large_decor": load_images("tiles/large_decor"),
            "grass": load_images("tiles/grass"),
            "stone": load_images("tiles/stone"),}

        self.tile_list = list(self.assets)
        self.tile_type = 0
        self.tile_variant = 0

        self.movement = [False, False, False, False]

        self.pos = [0, 0]

        self.scroll = [0, 0]

        self.mouse_x, self.mouse_y = pygame.mouse.get_pos()

    def run(self):
        while True:

            mouse_buttons = pygame.mouse.get_pressed()

            if mouse_buttons[0]:  # Left mouse button held

                self.mouse_x, self.mouse_y = pygame.mouse.get_pos()

                self.mouse_x = int(self.mouse_x * self.display.get_width() / self.screen.get_width())
                self.mouse_y = int(self.mouse_y * self.display.get_height() / self.screen.get_height())

                self.mouse_x = self.mouse_x + self.scroll[0]
                self.mouse_y = self.mouse_y + self.scroll[1]

                self.tile_x = int(self.mouse_x // 16)
                self.tile_y = int(self.mouse_y // 16)

                self.tilemap.tilemap[str(self.tile_x) + ";" + str(self.tile_y)] = {"type": self.tile_list[self.tile_type], "variant": self.tile_variant, "pos": (self.tile_x, self.tile_y)}

            for event in pygame.event.get():#how pygame registers events and such
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:# checks if the event type is pressing a key down
                    if event.key == pygame.K_w:
                        self.movement[2] = True
                    if event.key == pygame.K_s:
                        self.movement[3] = True
                    if event.key == pygame.K_d:
                        self.movement[1] = True
                    if event.key == pygame.K_a:
                        self.movement[0] = True
                    #if event.key == pygame.K_f:
                        #self.tile_x = self.pos[0] // 16
                        #self.tile_y = self.pos[1] // 16
                        #self.tilemap.tilemap[str(self.tile_x) + ";" + str(self.tile_y)] = {"type": self.tile_list[self.tile_type], "variant": self.tile_variant, "pos": (self.tile_x, self.tile_y)}
                    if event.key == pygame.K_RIGHT:
                        self.tile_type = (self.tile_type + 1) % len(self.tile_list)
                        if self.tile_variant > len(self.tile_list) - 1:
                            self.tile_variant = len(self.tile_list) - 1
                    if event.key == pygame.K_LEFT:
                        self.tile_type = (self.tile_type - 1) % len(self.tile_list)
                        if self.tile_variant < 0:
                            self.tile_variant = 0
                    if event.key == pygame.K_UP:
                        self.tile_variant = (self.tile_variant + 1) % len(self.tile_list[self.tile_type]) - 1
                    if event.key == pygame.K_DOWN:
                        self.tile_variant = (self.tile_variant - 1) % len(self.tile_list[self.tile_type]) - 1
                    if event.key == pygame.K_MINUS:
                        self.zoom /= 2
                    if event.key == pygame.K_EQUALS:
                        self.zoom *= 2
                if event.type == pygame.KEYUP:# checks if the event type is releasing a key
                    if event.key == pygame.K_w:
                        self.movement[2] = False
                    if event.key == pygame.K_s:
                        self.movement[3] = False
                    if event.key == pygame.K_d:
                        self.movement[1] = False
                    if event.key == pygame.K_a:
                        self.movement[0] = False

            if self.zoom <= 0:
                self.zoom = 0.1

            self.display = pygame.Surface((int(400 / self.zoom), int(400 / self.zoom)))

            self.display.fill((0, 200, 200))

            self.current_tile_img = self.assets[self.tile_list[self.tile_type]][self.tile_variant].copy()
            self.current_tile_img.set_alpha(100)

            self.display.blit(pygame.transform.scale(self.current_tile_img, (50, 50)), (50, 50))

            self.pos[0] += (self.movement[1] - self.movement[0])
            self.pos[1] += (self.movement[3] - self.movement[2])


            self.scroll[0] += (self.pos[0] - self.display.get_width() / 2 - self.scroll[0])
            self.scroll[1] += (self.pos[1] - self.display.get_height() / 2 - self.scroll[1])

            self.tilemap.render(self.display, offset=self.scroll)

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()))

            pygame.display.update()
            self.clock.tick(60)

Editor().run()