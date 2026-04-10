import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from ship import Ship
from bullet import Bullet
from target import Target
from button import Button

class TargetPractice:
    """Overall class to manage game assets and behavior for Target Practice."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.stats = GameStats(self)

        self.screen = pygame.display.set_mode(
    (self.settings.screen_width, self.settings.screen_height))
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height

        pygame.display.set_caption("Target Practice")

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.target = Target(self)
        
        self.game_active = False
        self.play_button = Button(self, "Play")

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            # Watch for keyboard and mouse events.
            self._check_events()
            
            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self.target.update()
                self._check_target_edges()

            self._update_screen()
            self.clock.tick(60)
    
    def _check_target_edges(self):
        """Check if the target hit the edge, and reverse direction."""
        if self.target.check_edges():
            self.settings.target_direction *= -1
    
    def _check_events(self):
        """Respond to keypresses and mouse events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
                
    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        if self.play_button.rect.collidepoint(mouse_pos) and not self.game_active:
            self._start_game_logic()

    def _start_game_logic(self):
        # Reset game settings and stats
        self.settings.initialize_dynamic_settings()
        self.stats.reset_stats()
        self.game_active = True
            
        # Clean up the screen
        self.bullets.empty()
        self.ship.center_ship()
        self.target.center_target()
            
        # Hide the cursor
        pygame.mouse.set_visible(False)

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_p and not self.game_active:
            self._start_game_logic()

    def _check_keyup_events(self, event):
        """Respond to releases."""
        if event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif event.key == pygame.K_RIGHT:
            self.ship.moving_right = False

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        """Update position of bullets and handle collisions."""
        self.bullets.update()

        # Check for collisions
        if pygame.sprite.spritecollideany(self.target, self.bullets):
            # Collision occurred! Clear bullets
            self.bullets.empty()
            self.settings.increase_speed()

        # Check for misses (bullets leaving the screen)
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
                self._handle_miss() # Helper method to track misses
    
    def _handle_miss(self):
        """Handle a bullet that missed the target."""
        self.stats.misses += 1
        print(f"Misses: {self.stats.misses}") # For debugging

        if self.stats.misses >= 3:
            self.game_active = False
            # Optional: Reset misses here if you want to restart
            self.stats.misses = 0

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)

        if self.game_active:
            # 1. Draw the ship
            self.ship.blitme()
            
            # 2. Draw the target
            self.screen.blit(self.target.image, self.target.rect)
            
            # 3. Draw all active bullets
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()
        
        else:
            # Draw the button only when the game is NOT active
            self.play_button.draw_button()

        # Always flip the screen at the very end
        pygame.display.flip()

if __name__ == '__main__':
    # Make a game instance, and run the game
    tp = TargetPractice()
    tp.run_game()
