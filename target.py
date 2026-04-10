import pygame

from pygame.sprite import Sprite


class Target(Sprite):
    """A class to represent a target rectangle."""

    def __init__(self, tp_game):
        """Initialize the target and set its starting position."""
        super().__init__()
        self.screen = tp_game.screen
        self.settings = tp_game.settings

        # Define the dimensions and color for the rectangle
        self.width, self.height = 100, 20
        self.color = (255, 0, 0)

        # Create the surface
        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(self.color)
        
        self.rect = self.image.get_rect()

        # Position the target at the right edge center
        self.rect.top = self.screen.get_rect().top + 20
        self.rect.centerx = self.screen.get_rect().centerx
        
        # Store the float position
        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if target is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        """Move the target right or left."""
        self.x += self.settings.target_speed * self.settings.target_direction
        self.rect.x = self.x
    
    def center_target(self):
        """Center the target on the right side of the screen."""
        # Reset the rect to the original target position
        self.rect.top = self.screen.get_rect().top + 20
        self.rect.centerx = self.screen.get_rect().centerx

        self.x = float(self.rect.x)
