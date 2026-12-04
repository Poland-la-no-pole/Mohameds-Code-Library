import pygame
import os

BASE_IMG_PATH = "GitHub/Mohameds-Code-Library/Images/"

def load_image(path):
    img = pygame.image.load(BASE_IMG_PATH + path).convert_alpha()
    img.set_colorkey((0, 0, 0))
    return img

def load_images(path):
    images = []
    for img_name in os.listdir(BASE_IMG_PATH + path):
        images.append(load_image(path + "/" + img_name))
    return images

class Animation:
    def __init__(self, images, img_dur, loop=True):
        self.images = images
        self.loop = loop
        self.img_dur = img_dur
        self.done = True
        self.frame = 0
    
    def copy(self):
        return Animation(self.images, self.img_dur, self.loop)

    def update(self):
        if self.loop:
            self.frame = (self.frame + 1) % (self.img_dur * len(self.images))
        else:
            self.frame = min(self.frame + 1, self.img_dur * len(self.images) - 1)
            if self.frame >= self.img_dur * len(self.images) - 1:
                self.frame.done = True

    def img(self):
        return self.images[int(self.frame / self.img_dur)]