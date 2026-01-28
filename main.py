from shot import Shot
import sys
from asteroidfield import AsteroidField
from asteroid import Asteroid
from player import Player
from logger import log_state, log_event
import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print (f"Screen width: {SCREEN_WIDTH}")
	print (f"Screen height: {SCREEN_HEIGHT}")
	pygame.init()
	clock = pygame.time.Clock()
	dt = 0
	shots = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	AsteroidField.containers = (updatable)
	Asteroid.containers = (asteroids, updatable, drawable)
	Player.containers = (updatable, drawable)
	Shot.containers = (shots, updatable, drawable)
	asteroidfield = AsteroidField()
	px = SCREEN_WIDTH / 2
	py = SCREEN_HEIGHT / 2
	player = Player(px, py)
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
        			return
		screen.fill((0, 0, 0))
		updatable.update(dt)
		for i in drawable:
			i.draw(screen)
		for i in asteroids:
			if i.collides_with(player) == True:
				log_event("player_hit")
				print("Game Over!")
				sys.exit()
			for e in shots:
				if i.collides_with(e) == True:
					log_event("asteroid_shot")
					e.kill()
					i.split()

		delta = clock.tick(60)
		dt = delta / 1000
		pygame.display.flip()
if __name__ == "__main__":
    main()
