import pygame
import os
import sys
import math
from core import Omnitrix

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BACKGROUND_COLOR = (10, 10, 30)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 120, 255)

class OmnitrixUI:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Omnitrix - Alien Selector")
        self.clock = pygame.time.Clock()
        
        # Load background images
        self.watch_bg = None
        self.face_img = None
        self.dile_img = None
        
        # Load images if they exist
        if os.path.exists("img/watch.png"):
            self.watch_bg = pygame.image.load("img/watch.png").convert_alpha()
            self.watch_bg = pygame.transform.scale(self.watch_bg, (400, 400))
        
        if os.path.exists("img/face.png"):
            self.face_img = pygame.image.load("img/face.png").convert_alpha()
            self.face_img = pygame.transform.scale(self.face_img, (180, 230))
        
        if os.path.exists("img/dile.png"):
            self.dile_img = pygame.image.load("img/dile.png").convert_alpha()
            self.dile_img = pygame.transform.scale(self.dile_img, (350, 350))
        
        # Load alien images
        self.alien_images = []
        self.alien_names = []
        
        if os.path.exists("img/aliens"):
            for filename in os.listdir("img/aliens"):
                if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                    img_path = os.path.join("img/aliens", filename)
                    img = pygame.image.load(img_path).convert_alpha()
                    img = pygame.transform.scale(img, (40, 40))  # Much smaller size
                    self.alien_images.append(img)
                    # Extract name from filename (without extension)
                    name = os.path.splitext(filename)[0].replace('-', ' ').title()
                    self.alien_names.append(name)
        
        # Initialize omnitrix
        self.omnitrix = Omnitrix()
        self.omnitrix.aliens = self.alien_names  # Set the alien names from images
        
        # Current selection index (starts at 0)
        self.current_selection = 0  # Index in the alien list
        
        # Omnitrix activation state
        self.active_mode = False  # Whether the alien selection mode is active
        
        # Font
        self.font_large = pygame.font.SysFont(None, 48)
        self.font_medium = pygame.font.SysFont(None, 36)
        self.font_small = pygame.font.SysFont(None, 24)
        
        # Scrolling animation
        self.scroll_offset = 0
        self.is_scrolling = False
        self.scroll_direction = 0  # -1 for left, 1 for right
        self.scroll_speed = 10
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP or event.key == pygame.K_RETURN:
                    # Accept/Transform action
                    if not self.active_mode:
                        # Enter active mode to show alien selection
                        self.active_mode = True
                    elif self.omnitrix.state == "IDLE" and not self.is_scrolling:
                        # Update omnitrix index to match current selection and transform
                        self.omnitrix.index = self.current_selection
                        self.omnitrix.activate()
                        # Exit active mode after transformation
                        self.active_mode = False
                
                elif event.key == pygame.K_DOWN:
                    # Cancel active mode or skip
                    if self.active_mode:
                        # Exit active mode
                        self.active_mode = False
                    elif not self.is_scrolling:
                        # Deny/Skip action - just move to next alien
                        self.move_alien(1)
                    
                elif event.key == pygame.K_LEFT and not self.is_scrolling and self.active_mode:
                    # Move to previous alien (only when active)
                    self.move_alien(1)
                    
                elif event.key == pygame.K_RIGHT and not self.is_scrolling and self.active_mode:
                    # Move to next alien (only when active)
                    self.move_alien(-1)
                    
                elif event.key == pygame.K_q:
                    return False
        
        return True
    
    def move_alien(self, direction):
        """Move to next/previous alien with animation"""
        if self.is_scrolling or len(self.omnitrix.aliens) <= 1:
            return
            
        self.is_scrolling = True
        self.scroll_direction = direction
        self.scroll_offset = 0
        
        # Update current selection with wrap-around
        self.current_selection = (self.current_selection + direction) % len(self.omnitrix.aliens)
    
    def update(self):
        # Handle scrolling animation
        if self.is_scrolling:
            self.scroll_offset += self.scroll_speed
            if self.scroll_offset >= 160:  # Width of one alien slot
                self.scroll_offset = 0
                self.is_scrolling = False
    
    def draw(self):
        # Clear screen
        self.screen.fill(BACKGROUND_COLOR)
        
        # Calculate center position for the watch
        watch_center_x = SCREEN_WIDTH // 2
        watch_center_y = SCREEN_HEIGHT // 2
        
        # Draw background watch image in the center
        # if not self.active_mode and self.watch_bg:
        watch_x = watch_center_x - self.watch_bg.get_width() // 2
        watch_y = watch_center_y - self.watch_bg.get_height() // 2
        self.screen.blit(self.watch_bg, (watch_x, watch_y))
                
        # Draw current alien face in the center of watch (only when not in active mode)
        if not self.active_mode and self.face_img and self.omnitrix.state != "ACTIVE":
            face_x = watch_center_x - self.face_img.get_width() // 2
            face_y = watch_center_y - self.face_img.get_height() // 2
            self.screen.blit(self.face_img, (face_x, face_y))
        else:
            face_x = watch_center_x - self.dile_img.get_width() // 2
            face_y = watch_center_y - self.dile_img.get_height() // 2
            self.screen.blit(self.dile_img, (face_x, face_y))
                
        # Draw the alien in the center of the watch if transforming
        if self.omnitrix.state == "ACTIVE" and self.current_selection < len(self.alien_images):
            # Draw the selected alien in the center of the watch
            alien_img = self.alien_images[self.current_selection]
            alien_x = watch_center_x - alien_img.get_width() // 2
            alien_y = watch_center_y - alien_img.get_height() // 2
            self.screen.blit(alien_img, (alien_x, alien_y))
                
        # Draw alien positions in a circular pattern around the watch: [][][ ][][] (when in active mode)
        if self.active_mode:
            slot_width = 50  # Smaller width
            slot_height = 70  # Smaller height
                    
            # Define positions for the 5 slots in a proper circular pattern
            positions = []
            radius = 100  # Smaller radius for circular placement
                    
            for i in range(5):
                # Position 0 is -2, 1 is -1, 2 is 0 (center), 3 is 1, 4 is 2
                position_offsets = [-2, -1, 0, 1, 2]
                # Calculate angle for circular placement: spread evenly around the circle
                # We want to place them around the watch face in a proper circle, rotated -90 degrees
                base_angle = -math.pi / 2  # Start from the top (rotated -90 degrees)
                angle_increment = math.pi / 4.35  # Divide the circle appropriately
                angle = base_angle + (i - 2) * angle_increment  # Center at index 2
                        
                # Calculate position around the watch in a circular pattern
                offset_x = int(radius * math.cos(angle))
                offset_y = int(radius * math.sin(angle))
                        
                slot_x = watch_center_x + offset_x - slot_width // 2
                slot_y = watch_center_y + offset_y - slot_height // 2
                        
                # Calculate which alien should appear in this slot based on the current selection
                actual_index = (self.current_selection + position_offsets[i]) % len(self.omnitrix.aliens) if self.omnitrix.aliens else -1
                        
                # Draw slot background-------------------------------------------------------------------
                #________________________________________________________________________________________
                # slot_rect = pygame.Rect(slot_x, slot_y, slot_width, slot_height)
                # if i == 2:  # Center slot is current selection
                #     pygame.draw.rect(self.screen, GREEN, slot_rect, 3)
                # else:
                #     pygame.draw.rect(self.screen, WHITE, slot_rect, 2)
                        
                # Draw alien image if available
                if actual_index >= 0 and actual_index < len(self.alien_images):
                    img_x = slot_x + (slot_width - 40) // 2
                    img_y = slot_y + (slot_height - 40) // 2  # Center vertically
                    self.screen.blit(self.alien_images[actual_index], (img_x, img_y))
                            
                    # Draw alien name below image
                    # name_text = self.font_small.render(self.omnitrix.aliens[actual_index][:6], True, WHITE)  # Even shorter names
                    # name_rect = name_text.get_rect(center=(slot_x + slot_width//2, slot_y + slot_height - 15))
                    # self.screen.blit(name_text, name_rect)
                else:
                    # Draw placeholder text if no alien
                    placeholder = self.font_small.render("A", True, RED if i == 2 else WHITE)  # Just single letter
                    placeholder_rect = placeholder.get_rect(center=(slot_x + slot_width//2, slot_y + slot_height//2))
                    self.screen.blit(placeholder, placeholder_rect)
        
        # Draw status information
        status_y = 50
        status_text = [
            f"Current Alien: {self.omnitrix.aliens[self.current_selection] if self.omnitrix.aliens and self.current_selection < len(self.omnitrix.aliens) else 'None'}",
            f"State: {self.omnitrix.state}",
            f"Energy: {self.omnitrix.energy}%",
            f"DNA Locked: {'Yes' if self.omnitrix.locked else 'No'}"
        ]
        
        for i, text in enumerate(status_text):
            rendered = self.font_small.render(text, True, WHITE)
            self.screen.blit(rendered, (20, status_y + i * 30))
        
        # Draw controls help
        controls = [
            "CONTROLS:",
            "UP/ENTER - Activate Selection",
            "DOWN - Cancel",
            "LEFT/RIGHT - Navigate Aliens",
            "Q - Quit"
        ]
        
        for i, text in enumerate(controls):
            rendered = self.font_small.render(text, True, BLUE)
            self.screen.blit(rendered, (SCREEN_WIDTH - 250, status_y + i * 25))
        
        # Update display
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    app = OmnitrixUI()
    app.run()