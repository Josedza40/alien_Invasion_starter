"""
Program Name: Alien Invasion - Battle Mode
Author: Jose Daniel Zambrano
Purpose: Create and display the Play button, handle its
         appearance, and detect mouse clicks to start the game.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 12, 2026
"""

import pygame.font

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    

class Button:
    """Represent an interactive button used to start or restart the game."""
    def __init__(self, game: 'AlienInvasion', msg):
        """Initialize the button's appearance, size, position, and label."""
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        self.font = pygame.font.Font(self.settings.font_file,
            self.settings.button_font_size)
        self.rect = pygame.Rect(0,0,self.settings.button_w, self.settings.button_h)
        self.rect.center = self.boundaries.center
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Render the button's text and center it inside the button."""
        self.msg_image = self.font.render(msg, True, self.settings.text_color, None)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center


    def draw(self):
        """Draw the button background and text on the game screen."""
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_clicked(self, mouse_pos):
        """Return True if the mouse position is inside the button."""
        return self.rect.collidepoint(mouse_pos)        



        