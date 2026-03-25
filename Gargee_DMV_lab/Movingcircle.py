# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 14:51:40 2026

@author: lab
"""

import pygame
import sys

# Initialize pygame
pygame.init()

# Screen settings
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Interactive Moving Circle")

# Circle properties
x, y = width // 2, height // 2
radius = 30
speed = 5

# Clock for controlling frame rate
clock = pygame.time.Clock()
fps = 60

# Main loop
running = True
while running:
    screen.fill((30, 30, 30))  # background color

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key controls
    keys = pygame.key.get_pressed()

    # Movement
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    # Increase/decrease speed
    if keys[pygame.K_w]:
        speed += 0.1
    if keys[pygame.K_s]:
        speed = max(0.1, speed - 0.1)

    # Increase/decrease size
    if keys[pygame.K_d]:
        radius += 1
    if keys[pygame.K_a]:
        radius = max(5, radius - 1)

    # Increase/decrease FPS
    if keys[pygame.K_e]:
        fps += 1
    if keys[pygame.K_q]:
        fps = max(10, fps - 1)

    # Draw circle
    pygame.draw.circle(screen, (0, 200, 255), (int(x), int(y)), int(radius))

    # Update display
    pygame.display.flip()

    # Control frame rate
    clock.tick(fps)

# Quit
pygame.quit()
sys.exit()