import pygame
import sys

class Game:
    def __init__(self):
        pygame.init()


        pygame.display.set_caption("pirate")
        self.screen = pygame.display.set_mode((800, 800))

        self.display = pygame.Surface((400, 400))

        self.clock = pygame.time.Clock()
    def run(self):
        while True:
            self.display.fill((0, 200, 200))

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()))

            for event in pygame.event.get():#how pygame registers events and such
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            pygame.display.update()
            self.clock.tick(60)

Game().run()