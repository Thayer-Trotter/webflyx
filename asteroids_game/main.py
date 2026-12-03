import pygame
import constants
from logger import log_state, log_event 
import math 
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot
import sys


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()   
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    game_asteroid_field = AsteroidField()
    new_player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(new_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
  
if __name__ == "__main__":
    main()

"""
class circle():
    def __init__(self, x, y, r):
        self.pos_x = x
        self.pos_y = y
        self.radius = r
    
    def overlapping(self, target: "Circle") -> bool:
        linear_direction = self.get_linear_direction(target)

        if linear_direction == 0:
            distance = self.get_hypotenuse(target)
        
        elif linear_direction == 1:
            distance = abs(self.pos_y - target.pos_y)
        
        else:
            distance = abs(self.pos_x - target.pos_x)

        return self.radius + target.radius >= distance

    def get_linear_direction(self, target) -> int:
        # return 1 when x axis is linear between both circles
        # return 2 when y axis is linear between both circles
        # return 0 when distance is not linear, use pathagorums theorum

        if self.pos_x == target.pos_x:
            return 1
        elif self.pos_y == target.pos_y:
            return 2
        else:
            return 0

    def get_hypotenuse(self, target) -> float:
        side_1 = abs(self.pos_x - target.pos_x)
        side_2 = abs(self.pos_y - target.pos_y)
        result = math.sqrt((side_1 ** 2) + (side_2 ** 2))

        return result


def main():
    print("started running")

    print("expected to overlap")
    circle1 = circle(1, 1, 2)
    circle2 = circle(1, 2, 2)

    if circle1.overlapping(circle2):
        print("circle1 is overlapping circle2")
    else:
        print("circle1 is not overlapping circle2")

    print("not expected to overlap")
    circle1 = circle(4, 4, 1)
    circle2 = circle(2, 2, 1)

    if circle1.overlapping(circle2):
        print("circle1 is overlapping circle2")
    else:
        print("circle1 is not overlapping circle2")

    print("expected to overlap linearly on x")
    circle1 = circle(4, 4, 1)
    circle2 = circle(4, 2, 1)

    if circle1.overlapping(circle2):
        print("circle1 is overlapping circle2")
    else:
        print("circle1 is not overlapping circle2")

    print("expected to overlap linearly on y")
    circle1 = circle(4, 4, 1)
    circle2 = circle(3, 4, 1)

    if circle1.overlapping(circle2):
        print("circle1 is overlapping circle2")
    else:
        print("circle1 is not overlapping circle2")

    print("not expected to overlap linearly on x")
    circle1 = circle(4, 4, 1)
    circle2 = circle(4, 0, 1)

    if circle1.overlapping(circle2):
        print("circle1 is overlapping circle2")
    else:
        print("circle1 is not overlapping circle2")

    print("not expected to overlap linearly on y")
    circle1 = circle(4, 4, 1)
    circle2 = circle(1, 4, 1)

    if circle1.overlapping(circle2):
        print("circle1 is overlapping circle2")
    else:
        print("circle1 is not overlapping circle2")
"""
