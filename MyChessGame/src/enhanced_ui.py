"""
Enhanced Professional Chess UI with Smooth Animations and Perfect Icons
"""

import pygame
import pygame.freetype
import os
import math
import time
from typing import Dict, List, Tuple, Optional, Any
from smooth_animations import SmoothUI, AnimationManager, EaseType

class EnhancedProfessionalUI(SmoothUI):
    """Enhanced UI with smooth animations and professional icons"""
    
    def __init__(self, width=1400, height=900):
        super().__init__()
        
        pygame.init()
        pygame.freetype.init()
        
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height), pygame.RESIZABLE | pygame.DOUBLEBUF)
        pygame.display.set_caption("Chess Dice Game - Enhanced Professional Edition")
        
        # Performance settings
        self.target_fps = 60
        self.current_fps = 60
        self.fps_display = True
        self.frame_count = 0
        self.fps_timer = time.time()
        
        # Load professional icons
        self.icons = self.load_professional_icons()
        
        # Enhanced themes
        self.init_enhanced_themes()
        
        # Load optimized fonts
        self.init_optimized_fonts()
        
        # UI state
        self.current_theme = "dark_professional"
        self.current_piece_style = "modern"
        
        # Layout calculations
        self.calculate_layout()
        
        # Animation states
        self.button_states = {}
        
    def load_professional_icons(self) -> Dict[str, Dict[int, pygame.Surface]]:
        """Load professional icons in multiple sizes"""
        icons = {}
        icons_dir = os.path.join(os.path.dirname(__file__), '..', 'assets', 'icons')
        
        icon_names = [
            'new_game', 'settings', 'themes', 'pieces', 'stats',
            'help', 'quit', 'dice', 'move', 'back', 'play'
        ]
        
        for icon_name in icon_names:
            icons[icon_name] = {}
            for size in [16, 24, 32, 48]:
                icon_path = os.path.join(icons_dir, f'{icon_name}.png')
                if os.path.exists(icon_path):
                    try:
                        icon = pygame.image.load(icon_path).convert_alpha()
                        icons[icon_name][size] = pygame.transform.smoothscale(icon, (size, size))
                    except:
                        icons[icon_name][size] = self.create_fallback_icon(icon_name, size)
                else:
                    icons[icon_name][size] = self.create_fallback_icon(icon_name, size)
        
        print(f"✅ Loaded {len(icons)} professional icons")
        return icons
    
    def create_fallback_icon(self, icon_name: str, size: int) -> pygame.Surface:
        """Create fallback icon if file not found"""
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        color = (64, 128, 255)
        center = size // 2
        
        if icon_name == 'quit':
            pygame.draw.line(surface, (255, 64, 64), (4, 4), (size-4, size-4), 3)
            pygame.draw.line(surface, (255, 64, 64), (size-4, 4), (4, size-4), 3)
        else:
            pygame.draw.circle(surface, color, (center, center), size//3, 2)
        
        return surface
    
    def init_enhanced_themes(self):
        """Initialize enhanced themes"""
        self.themes = {
            "dark_professional": {
                "name": "Dark Professional",
                "primary": (64, 128, 255),
                "secondary": (32, 64, 128),
                "accent": (0, 200, 100),
                "background": (18, 18, 24),
                "surface": (24, 24, 32),
                "text_primary": (255, 255, 255),
                "text_secondary": (160, 160, 180),
                "success": (0, 200, 100),
                "warning": (255, 165, 0),
                "error": (255, 64, 64),
                "board_light": (240, 217, 181),
                "board_dark": (181, 136, 99),
                "shadow": (0, 0, 0, 60),
                "glow": (64, 128, 255, 100)
            }
        }
    
    def init_optimized_fonts(self):
        """Initialize optimized fonts"""
        try:
            self.fonts = {
                'title': pygame.freetype.SysFont('Segoe UI', 32, bold=True),
                'header': pygame.freetype.SysFont('Segoe UI', 24, bold=True),
                'body': pygame.freetype.SysFont('Segoe UI', 16),
                'small': pygame.freetype.SysFont('Segoe UI', 12),
                'button': pygame.freetype.SysFont('Segoe UI', 14, bold=True)
            }
        except:
            self.fonts = {
                'title': pygame.freetype.Font(None, 32),
                'header': pygame.freetype.Font(None, 24),
                'body': pygame.freetype.Font(None, 16),
                'small': pygame.freetype.Font(None, 12),
                'button': pygame.freetype.Font(None, 14)
            }
    
    def calculate_layout(self):
        """Calculate responsive layout dimensions"""
        self.sidebar_width = min(380, self.width // 4)
        self.header_height = 70
        self.board_margin = 40
        
        available_board_width = self.width - self.sidebar_width - 2 * self.board_margin
        available_board_height = self.height - self.header_height - 2 * self.board_margin
        
        self.board_size = min(available_board_width, available_board_height)
        self.square_size = self.board_size // 8
        self.board_size = self.square_size * 8
        
        self.board_x = (self.width - self.sidebar_width - self.board_size) // 2
        self.board_y = self.header_height + (self.height - self.header_height - self.board_size) // 2
        self.sidebar_x = self.width - self.sidebar_width
    
    def get_theme(self) -> Dict[str, Any]:
        """Get current theme"""
        return self.themes.get(self.current_theme, self.themes["dark_professional"])
    
    def draw_enhanced_button(self, x: int, y: int, width: int, height: int,
                           text: str, style: str = "primary", icon_name: str = None,
                           button_id: str = None, hovered: bool = False) -> pygame.Rect:
        """Draw enhanced button with smooth animations"""
        theme = self.get_theme()
        
        # Button animations
        if button_id:
            if button_id not in self.button_states:
                self.button_states[button_id] = {
                    'hover_scale': 1.0,
                    'glow_alpha': 0
                }
            
            target_scale = 1.02 if hovered else 1.0
            target_glow = 60 if hovered else 0
            
            state = self.button_states[button_id]
            state['hover_scale'] += (target_scale - state['hover_scale']) * 0.2
            state['glow_alpha'] += (target_glow - state['glow_alpha']) * 0.15
        
        # Get colors based on style
        if style == "primary":
            bg_color = theme["primary"]
            border_color = theme["secondary"]
        elif style == "success":
            bg_color = theme["success"]
            border_color = self.darken_color(theme["success"], 20)
        elif style == "error":
            bg_color = theme["error"]
            border_color = self.darken_color(theme["error"], 20)
        else:
            bg_color = theme["surface"]
            border_color = theme["primary"]
        
        if hovered:
            bg_color = self.lighten_color(bg_color, 15)
        
        # Calculate button rect with scale
        if button_id and button_id in self.button_states:
            scale = self.button_states[button_id]['hover_scale']
            scaled_width = int(width * scale)
            scaled_height = int(height * scale)
            button_rect = pygame.Rect(
                x - (scaled_width - width) // 2,
                y - (scaled_height - height) // 2,
                scaled_width,
                scaled_height
            )
        else:
            button_rect = pygame.Rect(x, y, width, height)
        
        # Draw glow effect
        if button_id and button_id in self.button_states:
            glow_alpha = int(self.button_states[button_id]['glow_alpha'])
            if glow_alpha > 0:
                glow_surf = pygame.Surface((width + 20, height + 20), pygame.SRCALPHA)
                glow_color = (*theme["glow"][:3], glow_alpha)
                pygame.draw.rect(glow_surf, glow_color, 
                               (0, 0, width + 20, height + 20), border_radius=12)
                self.screen.blit(glow_surf, (x - 10, y - 10))
        
        # Draw button background
        self.draw_smooth_rect(self.screen, bg_color, button_rect, 8)
        
        # Draw border
        pygame.draw.rect(self.screen, border_color, button_rect, 2, border_radius=8)
        
        # Draw icon and text
        content_x = button_rect.x + 10
        
        if icon_name and icon_name in self.icons:
            icon_size = min(24, height - 8)
            if icon_size in self.icons[icon_name]:
                icon = self.icons[icon_name][icon_size]
                icon_y = button_rect.y + (height - icon_size) // 2
                self.screen.blit(icon, (content_x, icon_y))
                content_x += icon_size + 8
        
        # Draw text
        if text:
            text_color = theme["text_primary"] if style != "primary" else (255, 255, 255)
            text_surface, text_rect = self.fonts['button'].render(text, text_color)
            text_y = button_rect.y + (height - text_rect.height) // 2
            self.screen.blit(text_surface, (content_x, text_y))
        
        return button_rect
    
    def draw_fps_counter(self):
        """Draw FPS counter"""
        if not self.fps_display:
            return
        
        fps_text = f"FPS: {self.current_fps:.1f}"
        
        if self.current_fps >= 55:
            color = (0, 255, 0)
        elif self.current_fps >= 40:
            color = (255, 255, 0)
        else:
            color = (255, 0, 0)
        
        text_surface, text_rect = self.fonts['small'].render(fps_text, color)
        self.screen.blit(text_surface, (self.width - text_rect.width - 10, 10))
    
    def update_performance(self, dt: float):
        """Update performance metrics"""
        super().update(dt, self.current_fps)
        
        self.frame_count += 1
        current_time = time.time()
        
        if current_time - self.fps_timer >= 1.0:
            self.current_fps = self.frame_count / (current_time - self.fps_timer)
            self.frame_count = 0
            self.fps_timer = current_time
    
    def optimize_rendering(self) -> bool:
        """Check if rendering should be optimized"""
        return self.current_fps < 45
    
    def darken_color(self, color: Tuple[int, int, int], amount: int) -> Tuple[int, int, int]:
        """Darken a color by amount"""
        return tuple(max(0, c - amount) for c in color[:3])
    
    def lighten_color(self, color: Tuple[int, int, int], amount: int) -> Tuple[int, int, int]:
        """Lighten a color by amount"""
        return tuple(min(255, c + amount) for c in color[:3])
    
    def create_particle_explosion(self, x: int, y: int, color: Tuple[int, int, int]):
        """Create particle explosion effect"""
        for _ in range(15):
            angle = pygame.math.random() * 2 * math.pi
            speed = pygame.math.random() * 150 + 50
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed - 50
            
            size = pygame.math.random() * 4 + 2
            life = pygame.math.random() * 1.0 + 0.5
            
            self.animation_manager.add_particle(x, y, vx, vy, color, size, life)
