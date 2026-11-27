"""
Program Name: Alien Invasion - Battle Mode
Author: Jose Daniel Zambrano
Purpose: Manage player lives, level progression, and
         game statistics, including saved high scores.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 27, 2026
"""




#from pathlib import Path
import json

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameStats():
    class GameStats:
     """Track the player's lives, current level, and scoring information."""


    def __init__(self, game: 'AlienInvasion'):
        """Initialize game statistics and load saved high scores."""
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        self.init_saved_scores()
        self.reset_stats()

    def init_saved_scores(self):
        """Load the saved high score or initialize a new score file."""
        self.path = self.settings.scores_file
        if self.path.exists() and self.path.stat().st_size > 0:
            contents = self.path.read_text()
            scores = json.loads(contents)
            self.hi_score = scores.get('hi_score', 0)
        else:
            self.hi_score = 0
            self.save_scores()

    def save_scores(self):
        """Save the current high score to a JSON file."""
        scores = {
            'hi_score': self.hi_score
        }   
        contents = json.dumps(scores, indent=4)
        try:
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f"File Not Found: {e}")

    def reset_stats(self):
        """Reset player lives, current score, and level."""
        self.ship_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def update(self, collisions):
        """Update score statistics after aliens are destroyed."""
        
        # update score
        self._update_score(collisions)
        
        # update max_score
        self._update_max_score()
        
        # update high_score 
        self._update_hi_score()   

    def _update_max_score(self):
        """Update the maximum score for the current session."""
        if self.score > self.max_score:
            self.max_score = self.score
        #print(f'Max: {self.max_score}') 

    def _update_hi_score(self):
        """Update the highest score when a new record is reached."""
        if self.score > self.hi_score:
            self.hi_score = self.score
        #print(f'Hi: {self.hi_score}')    


    def _update_score(self, collisions):
        """Add points based on the destroyed aliens."""
        for alien in collisions.values():
            self.score += self.settings.alien_points
        #print(f'Basic: {self.score}')

    def update_level(self):
        """Increase the current game level by one."""
        self.level += 1
        #print(self.level)





        
