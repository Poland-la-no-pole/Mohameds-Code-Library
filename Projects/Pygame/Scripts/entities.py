import pygame


class PhysicsEntity:
    def __init__(self, game, e_type, pos, size):
        self.game = game
        self.e_type = e_type
        self.pos = list(pos)
        self.size = size
        self.velocity = [0, 0]
        self.gravity = .3

        self.action = ""
        self.anim_offset = (-3, -3)
        self.flip = False
        self.set_action("idle")

        self.collisions =  {"up": {"Value": False}, "down": {"Value": False}, "left": {"Value": False}, "right": {"Value": False}, "entity": {"Value": False}}

    def rect(self):
        return pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

    def set_action(self, action):
        if action != self.action:
            self.action = action
            self.animation = self.game.assets[self.e_type + "/" + self.action].copy()

    def update(self, tilemap, movement=(0, 0)):
        frame_movement = (movement[0] + self.velocity[0], movement[1] + self.velocity[1])

        self.pos[0] += frame_movement[0]

        self.hardstop_x(tilemap, frame_movement)

        self.pos[1] += frame_movement[1]

        self.hardstop_y(tilemap, frame_movement)

        if self.collisions["down"]["Value"] or self.collisions["up"]["Value"]:
            self.velocity[1] = 0
        else:
            self.velocity[1] = min(200, self.velocity[1] + self.gravity)


        if movement[0] < 0:
            self.flip = True
        if movement[0] > 0:
            self.flip = False

        self.animation.update()

    def render(self, surf, offset=(0, 0)):
        surf.blit(pygame.transform.flip(self.animation.img(), self.flip, False), (self.pos[0] - offset[0] + self.anim_offset[0], self.pos[1] - offset[1] + self.anim_offset[1]))
        #surf.blit(self.game.assets[self.e_type], (self.pos[0] - offset[0], self.pos[1] - offset[1]))

    def hardstop_x(self, tilemap, frame_movement):
        entity_rect = self.rect()
        for rect in tilemap.physics_rects_around(self.pos):
            if entity_rect.colliderect(rect):
                if frame_movement[0] > 0:
                    entity_rect.right = rect.left
                    self.collisions["right"]["Value"] = True
                if frame_movement[0] < 0:
                    entity_rect.left = rect.right
                    self.collisions["left"]["Value"] = True
                self.pos[0] = entity_rect.x
    
    def hardstop_y(self, tilemap, frame_movement):
        entity_rect = self.rect()
        for rect in tilemap.physics_rects_around(self.pos):
            if entity_rect.colliderect(rect):
                if frame_movement[1] > 0:
                    entity_rect.bottom = rect.top
                    self.collisions["down"]["Value"] = True
                if frame_movement[1] < 0:
                    entity_rect.top = rect.bottom
                    self.collisions["up"]["Value"] = True
                self.pos[1] = entity_rect.y

class Player(PhysicsEntity):
    def __init__(self, game, e_type, pos, size, logic="Physics"):
        super().__init__(game, "player", pos, size)
        self.airtime = 0
        self.on_ground = False
        self.logic = logic

        if self.logic == "Top_Down":
            self.gravity = 0

    def jump(self):
        if self.collisions["down"]["Value"]:
            self.velocity[1] = -6
            self.collisions["down"]["Value"] = False

    def update(self, tilemap, movement=(0, 0)):
        super().update(tilemap, movement=movement)

        for side in self.collisions:
            check = self.rect()
            if side == "up":
                check.y -= 1
            if side == "down":
                check.y += 1
            if side == "right":
                check.x += 1
            if side == "left":
                check.x -= 1

            for rect in tilemap.physics_rects_around(self.pos):
                if check.colliderect(rect):
                    self.collisions[side]["Value"] = True
                    break

        if self.collisions["down"]["Value"]:
            self.airtime = 0
        else:
            self.airtime += 1

        if self.airtime >= 4:
            self.set_action("jump")

        elif movement[0] != 0:
            self.set_action("run")

        else:
            self.set_action("idle")

class Enemy(PhysicsEntity):
    def __init__(self, game, e_type, pos, size):
        super().__init__(game, "enemy", pos, size)
        self.border = (self.pos[0] - 50, self.pos[0] + 50)
        self.velocity[0] = .5

    def update(self, tilemap, movement=(0, 0)):

        self.movement = movement

        if self.pos[0] <= self.border[0] or self.collisions["left"]["Value"]:
            self.velocity[0] = .5
            self.flip = False
        if self.pos[0] >= self.border[1] or self.collisions["right"]["Value"]:
            self.velocity[0] = -.5
            self.flip = True

        super().update(tilemap, movement=self.movement)

        for side in self.collisions:
            check = self.rect()
            if side == "up":
                check.y -= 1
            if side == "down":
                check.y += 1
            if side == "right":
                check.x += 1
            if side == "left":
                check.x -= 1

            for rect in tilemap.physics_rects_around(self.pos):
                if check.colliderect(rect):
                    self.collisions[side]["Value"] = True
                    break

        if movement[0] != 0:
            self.set_action("run")

        else:
            self.set_action("idle")