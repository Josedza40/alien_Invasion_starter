"""
Program Name: Alien Invasion - Battle Mode
Author: Jose Daniel Zambrano
Purpose: Represent alien enemies, including movement,
         health values, damage handling, and drawing.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 27, 2026
"""


import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet

class Alien(Sprite):
    """Represent an alien enemy with movement and health."""
    def __init__(self, fleet : 'AlienFleet', x: float, y: float, health = 1):
        """
    Initialize an alien with its position and health.

    Args:
        fleet: The fleet this alien belongs to.
        x: Starting horizontal position.
        y: Starting vertical position.
        health: Number of hits required to destroy the alien.
        """

        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings
        self.health = health

        self.image = pygame.image.load(self.settings.alien_file)
        self.image = pygame.transform.scale(self.image,
        (self.settings.alien_w, self.settings.alien_h)
        )
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.y = float(self.rect.y)
        self.x = float(self.rect.x)


    def update(self):
            """Move the alien according to the fleet's direction and speed."""
            temp_speed = self.settings.fleet_speed

            
                
            self.x += temp_speed * self.fleet.fleet_direction
            self.rect.x = self.x
            self.rect.y = self.y

    def check_edges(self):
         """Check whether the alien has reached a screen edge."""
         return (self.rect.right >= self.boundaries.right or self.rect.left <= self.boundaries.left)

    def draw_alien(self):
        """Draw the alien image at its current position."""
        self.screen.blit(self.image, self.rect)

    def take_damage(self, damage = 1):
         """
         Reduce the alien's health when hit by a bullet.

         Args:
            damage: Amount of heakth removed.

         Returns:
            bool: True if the alien has not healths remaining   
         """      

         self.health -= damage

         return self.health <= 0