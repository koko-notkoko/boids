import pygame
import math
import random
import time

pygame.init()
pygame.time.Clock().tick(60)

width = 1200
height = 750

amount = 0

visionRadius = 85
pushDistance = 35

speed = 0.5
speedLimit = 10
friction = 0.999

boids = []

for i in range(amount):
    boids.append([(random.random() * width), (random.random() * height), (random.random() * speed) - (speed/2), (random.random() * speed) - (speed/2)])

screen = pygame.display.set_mode((width, height))

running = True
while running:
    pygame.time.Clock().tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            clickX, clickY = event.pos
            boids.append([clickX, clickY, 0, 0])
    screen.fill((255, 255, 255))
    for boid in boids:
        pygame.draw.circle(screen, (0,0,0), (boid[0], boid[1]), 3)
        boid[0] += (boid[2])
        boid[0] %= width
        boid[1] += (boid[3])
        boid[1] %= height

        boid[2] *= friction
        boid[3] *= friction

        neighbors = 0
        averageVX = 0
        averageVY = 0
        centerX = 0
        centerY = 0
        mouseX, mouseY = pygame.mouse.get_pos()

        for other in boids:
            if other == boid:
                continue
            dx = other[0] - boid[0]
            dy = other[1] - boid[1]
            distance = math.sqrt((dx ** 2) + (dy ** 2))

            if distance < visionRadius:
                averageVX += other[2]
                averageVY += other[3]
                centerX += other[0]
                centerY += other[1]
                neighbors += 1
#                pygame.draw.line(screen, (0,0,0), (boid[0], boid[1]), (other[0], other[1]), 1)
            if distance < pushDistance:
                boid[2] -= dx * 0.02
                boid[3] -= dy * 0.02
        if neighbors > 0:
            averageVX /= neighbors
            averageVY /= neighbors
            centerX /= neighbors
            centerY /= neighbors
            dx = centerX - boid[0]
            dy = centerY - boid[1]
            dmx = mouseX - boid[0]
            dmy = mouseY - boid[1]

            boid[2] += averageVX * 0.06
            boid[2] += dx * 0.004
            boid[2] += dmx * 0.0002
            boid[3] += averageVY * 0.06
            boid[3] += dy * 0.004
            boid[3] += dmy * 0.0002
            boid[2] += (random.random()*3 - 1.5) * 0.05
            boid[3] += (random.random()*3 - 1.5) * 0.05

        
        speedMag = math.sqrt(boid[2]**2 + boid[3]**2)
        if speedMag > speedLimit:
            boid[2] = (boid[2]/speedMag) * speedLimit
            boid[3] = (boid[3]/speedMag) * speedLimit

    if round(random.random()) == 1:
        boids.append([400, 300, 0, 0])
            
    pygame.display.flip()

pygame.quit()