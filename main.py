import pygame
import constants
from logger import log_state
import Player

def main():
    print("Starting Asteroids with pygame version: (%s)" %  pygame.version.ver)
    print("Screen width: %d" % (constants.SCREEN_WIDTH))
    print("Screen height: %d" % (constants.SCREEN_HEIGHT))
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    pygame.time.Clock()
    dt=0
    player = Player.Player(constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2)

    while True:
        log_state()
        dt = (pygame.time.Clock().tick(60)) / 1000
        for event in pygame.event.get():
            screen.fill("black")
            player.update(dt)
            player.draw(screen)
            pygame.display.flip()
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            pass



if __name__ == "__main__":
    main()
