import pygame
import constants
from logger import log_state

def main():
    print("Starting Asteroids with pygame version: (%s)" %  pygame.version.ver)
    print("Screen width: %d" % (constants.SCREEN_WIDTH))
    print("Screen height: %d" % (constants.SCREEN_HEIGHT))
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    while True:
        log_state()
        for event in pygame.event.get():
            screen.fill("black")
            pygame.display.flip()
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            pass

if __name__ == "__main__":
    main()
