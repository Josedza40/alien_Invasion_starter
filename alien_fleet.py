"""
Program Name: Alien Invasion - Battle Mode
Author: Jose Daniel Zambrano
Purpose: Manage alien fleet formation, movement, enemy health
         assignments, collision detection, and fleet status.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 27, 2026
"""


import pygame
from alien import Alien
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class AlienFleet:
    """Manage the creation, movement, and collision of alien enemies."""
    def __init__(self, game: 'AlienInvasion'):
        """Initialize the alien fleet and its movement settings."""
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self.create_fleet()

    def create_fleet(self):
        """Calculate fleet dimensions and create the alien fleet."""
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
        screen_w = self.settings.screen_w
        screen_h = self.settings.screen_h

        fleet_w, fleet_h = self.calculate_fleet_size(alien_w, screen_w, alien_h, screen_h)

        x_offset, y_offset = self.calculate_offsets(alien_w, alien_h, screen_w, fleet_w, fleet_h)

        self._create_rectangle_fleet(alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset)

    def _create_rectangle_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset):
        """Create aliens in a spaced formation with different health values"""
        for row in range(fleet_h):
            for col in range(fleet_w):
                current_x = alien_w * col + x_offset
                current_y = alien_h * row + y_offset

                if col % 2 == 0 or row % 2 == 0:
                    continue
                health = 1 + (row % 3)

                self._create_alien(current_x, current_y, health)

            

    def calculate_offsets(self, alien_w, alien_h, screen_w, fleet_w, fleet_h):
        """Calculate the starting offsets used to center the fleet."""
        half_screen = self.settings.screen_h // 2
        fleet_horizontal_space = fleet_w * alien_w
        fleet_vertical_space = fleet_h * alien_h

        x_offset = int((screen_w - fleet_horizontal_space) // 2)
        y_offset = int((half_screen - fleet_vertical_space) // 2)
        return x_offset,y_offset

    def calculate_fleet_size(self, alien_w, screen_w, alien_h, screen_h):
        """Determine how many alien rows and columns fit on screen."""
        fleet_w = screen_w // alien_w
        fleet_h = (screen_h / 2) // alien_h

        if fleet_w % 2 == 0:
            fleet_w -= 1
        else:
            fleet_w -= 2

        if fleet_h % 2 == 0:
            fleet_h -= 1
        else:
            fleet_h -= 2

        return int(fleet_w), int(fleet_h)

    def _create_alien(self, current_x: int, current_y: int, health = 1):
        """Create an alien with a specific amount of health"""
        new_alien = Alien(self, current_x, current_y, health)
        self.fleet.add(new_alien)

    def _check_fleet_edges(self):
        """Reverse fleet direction when an alien reaches a screen edge."""
        alien: Alien
        for alien in self.fleet:
            if alien.check_edges():
                self._drop_alien_fleet()
                self.fleet_direction *= -1
                break  

    def _drop_alien_fleet(self):
        """Move all aliens downward when the fleet changes direction."""
        for alien in self.fleet:
            alien.y += self.fleet_drop_speed

            

    def update_fleet(self):
        """Check fleet boundaries and update alien positions."""
        self._check_fleet_edges()
        self.fleet.update()

    def draw(self):
        """Draw all aliens in the fleet on the game screen."""
        alien: 'Alien'
        for alien in self.fleet:
            alien.draw_alien()

    def check_collisions(self, other_group):
        """
        Check bullet collisions and apply damage to aliens.

        Args:
            other_groups: The group contatingn player bullets.

        Returns: 
            list: ALiens that were destroyed by collisions.     
        """
        collisions = pygame.sprite.groupcollide(self.fleet, other_group, False, True)

        destroyed_aliens = []

        for alien, bullets in collisions.items():
            for bullet in bullets:
                if alien.take_damage():
                    alien.kill()
                    destroyed_aliens.append(alien)
                    break
        return destroyed_aliens          


    def check_fleet_bottom(self):
        """Return True when an alien reaches the bottom of the screen."""
        alien: Alien
        for alien in self.fleet:
            if alien.rect.bottom >= self.settings.screen_h:
                return True
        return False
    
    def check_destroyed_status(self):
        """Return True when no aliens remain in the fleet."""
        return not self.fleet
        

