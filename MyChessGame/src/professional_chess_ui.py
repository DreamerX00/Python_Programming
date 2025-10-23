"""
Professional Chess Game UI - Modern React-like Interface
Beautiful, responsive, and professional chess game interface with perfect icons
"""

import pygame
import pygame.freetype
import chess
import math
import os
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from enum import Enum
import json

class UIState(Enum):
    MENU = "menu"
    GAME = "game"
    SETTINGS = "settings"
    THEMES = "themes"
    STATS = "stats"

@dataclass
class Theme:
    """Professional theme configuration"""
    name: str
    primary: Tuple[int, int, int]
    secondary: Tuple[int, int, int]
    accent: Tuple[int, int, int]
    background: Tuple[int, int, int]
    surface: Tuple[int, int, int]
    text_primary: Tuple[int, int, int]
    text_secondary: Tuple[int, int, int]
    success: Tuple[int, int, int]
    warning: Tuple[int, int, int]
    error: Tuple[int, int, int]
    board_light: Tuple[int, int, int]
    board_dark: Tuple[int, int, int]

class ProfessionalChessUI:
    """God-level professional chess game interface"""
    
    def __init__(self, width=1400, height=900):
        pygame.init()
        pygame.freetype.init()
        
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
        pygame.display.set_caption("Chess Dice Game - Professional Edition")
        
        # Load icon
        self.set_window_icon()
        
        # State management
        self.ui_state = UIState.MENU
        self.current_theme = "dark_professional"
        self.current_piece_style = "modern"  # modern, traditional, royal
        
        # Initialize themes
        self.init_themes()
        
        # Initialize fonts
        self.init_fonts()
        
        # Board configuration
        self.board_margin = 50
        self.sidebar_width = 350
        self.header_height = 80
        self.board_size = min(width - self.sidebar_width - 2 * self.board_margin, 
                             height - self.header_height - 2 * self.board_margin)
        self.square_size = self.board_size // 8
        
        # Update board size to be perfectly divisible
        self.board_size = self.square_size * 8
        
        # Calculate positions
        self.board_x = (width - self.sidebar_width - self.board_size) // 2
        self.board_y = self.header_height + (height - self.header_height - self.board_size) // 2
        self.sidebar_x = width - self.sidebar_width
        
        # Animation system
        self.animations = {}
        self.particles = []
        
        # Information panel system
        self.info_panel = None
        self.info_panel_timer = 0
        self.info_panel_duration = 5000  # 5 seconds
        
        # Performance monitoring
        self.performance_data = {
            'fps': 60.0,
            'frame_time': 16.67,
            'memory': 0.0
        }
        
        # Load professional piece icons
        self.piece_icons = self.load_professional_pieces()
        
        # Load UI icons
        self.ui_icons = self.load_ui_icons()
        
        # UI components
        self.buttons = {}
        self.cards = {}
        
        # Game state
        self.selected_square = None
        self.legal_moves = []
        self.last_move = None
        self.hover_square = None
        
        # Enhanced visual effects
        self.glow_effects = {}
        self.smooth_transitions = {}
        self.fps_counter = 0
        self.fps_timer = 0
        self.current_fps = 60
        self.shadows_enabled = True
        self.animations_enabled = True
        
    def set_window_icon(self):
        """Set a professional window icon"""
        # Create a simple chess piece icon
        icon_size = 32
        icon = pygame.Surface((icon_size, icon_size), pygame.SRCALPHA)
        
        # Draw a king silhouette
        pygame.draw.circle(icon, (255, 255, 255), (16, 20), 8)
        pygame.draw.rect(icon, (255, 255, 255), (12, 16, 8, 12))
        pygame.draw.rect(icon, (255, 255, 255), (8, 25, 16, 4))
        
        # Crown
        pygame.draw.polygon(icon, (255, 255, 255), [(10, 8), (14, 12), (18, 8), (22, 12), (16, 4)])
        
        pygame.display.set_icon(icon)
    
    def init_themes(self):
        """Initialize professional themes"""
        self.themes = {
            "dark_professional": Theme(
                name="Dark Professional",
                primary=(45, 52, 54),
                secondary=(99, 110, 114),
                accent=(52, 152, 219),
                background=(33, 37, 41),
                surface=(52, 58, 64),
                text_primary=(248, 249, 250),
                text_secondary=(173, 181, 189),
                success=(40, 167, 69),
                warning=(255, 193, 7),
                error=(220, 53, 69),
                board_light=(240, 217, 181),
                board_dark=(181, 136, 99)
            ),
            "light_modern": Theme(
                name="Light Modern",
                primary=(52, 152, 219),
                secondary=(149, 165, 166),
                accent=(46, 204, 113),
                background=(248, 249, 250),
                surface=(255, 255, 255),
                text_primary=(33, 37, 41),
                text_secondary=(108, 117, 125),
                success=(40, 167, 69),
                warning=(255, 193, 7),
                error=(220, 53, 69),
                board_light=(255, 248, 235),
                board_dark=(205, 170, 125)
            ),
            "royal_purple": Theme(
                name="Royal Purple",
                primary=(106, 27, 154),
                secondary=(142, 68, 173),
                accent=(186, 85, 211),
                background=(25, 25, 40),
                surface=(40, 40, 60),
                text_primary=(255, 255, 255),
                text_secondary=(200, 200, 220),
                success=(46, 125, 50),
                warning=(255, 183, 77),
                error=(244, 67, 54),
                board_light=(245, 230, 255),
                board_dark=(150, 100, 180)
            ),
            "ocean_blue": Theme(
                name="Ocean Blue",
                primary=(13, 71, 161),
                secondary=(25, 118, 210),
                accent=(33, 150, 243),
                background=(21, 32, 43),
                surface=(38, 50, 65),
                text_primary=(255, 255, 255),
                text_secondary=(176, 190, 197),
                success=(46, 125, 50),
                warning=(255, 183, 77),
                error=(244, 67, 54),
                board_light=(227, 242, 253),
                board_dark=(144, 202, 249)
            ),
            "forest_green": Theme(
                name="Forest Green",
                primary=(27, 94, 32),
                secondary=(46, 125, 50),
                accent=(76, 175, 80),
                background=(26, 35, 39),
                surface=(38, 50, 56),
                text_primary=(255, 255, 255),
                text_secondary=(176, 190, 197),
                success=(102, 187, 106),
                warning=(255, 183, 77),
                error=(244, 67, 54),
                board_light=(232, 245, 233),
                board_dark=(165, 214, 167)
            )
        }
    
    def init_fonts(self):
        """Initialize professional typography"""
        self.fonts = {
            'title': pygame.freetype.SysFont('Segoe UI', 32, bold=True),
            'heading': pygame.freetype.SysFont('Segoe UI', 24, bold=True),
            'subheading': pygame.freetype.SysFont('Segoe UI', 18, bold=True),
            'body': pygame.freetype.SysFont('Segoe UI', 16),
            'body_bold': pygame.freetype.SysFont('Segoe UI', 16, bold=True),
            'caption': pygame.freetype.SysFont('Segoe UI', 14),
            'small': pygame.freetype.SysFont('Segoe UI', 12),
            'icon': pygame.freetype.SysFont('Segoe UI Symbol', 20)
        }
    
    def get_theme(self) -> Theme:
        """Get current theme"""
        return self.themes[self.current_theme]
    
    def set_piece_style(self, style: str):
        """Change piece style and reload pieces"""
        if style in ["modern", "traditional", "royal"]:
            self.current_piece_style = style
            self.piece_icons = self.load_professional_pieces()
            print(f"✅ Switched to {style} piece style with larger size")
    
    def reload_pieces_with_new_size(self):
        """Reload all pieces with updated sizing"""
        self.piece_icons = self.load_professional_pieces()
        print(f"🔄 Reloaded pieces with size: {int(self.square_size * 0.95)}px")
    
    def get_piece_style_options(self) -> List[str]:
        """Get available piece styles"""
        return ["modern", "traditional", "royal"]
    
    def cycle_piece_style(self):
        """Cycle through piece styles"""
        styles = self.get_piece_style_options()
        current_index = styles.index(self.current_piece_style)
        next_index = (current_index + 1) % len(styles)
        self.set_piece_style(styles[next_index])
    
    def load_professional_pieces(self) -> Dict[str, pygame.Surface]:
        """Load professional chess piece icons from assets with multiple style options"""
        pieces = {}
        piece_size = int(self.square_size * 0.95)  # Make pieces nearly fill the entire square
        
        # Assets path
        assets_path = os.path.join(os.path.dirname(__file__), '..', 'assets', 'pieces')
        
        # Define piece styles based on current selection  
        piece_styles = {
            "modern": {
                'wp': 'white-pawn', 'wr': 'white-rook', 'wn': 'white-knight',
                'wb': 'white-bishop', 'wq': 'white-queen', 'wk': 'white-king',
                'bp': 'black-pawn', 'br': 'black-rook', 'bn': 'black-knight',
                'bb': 'black-bishop', 'bq': 'black-queen', 'bk': 'black-king'
            },
            "traditional": {
                'wp': 'white-pawn', 'wr': 'white-rook', 'wn': 'white-knight',
                'wb': 'white-bishop', 'wq': 'white-queen', 'wk': 'white-king',
                'bp': 'black-pawn', 'br': 'black-rook', 'bn': 'black-knight',
                'bb': 'black-bishop', 'bq': 'black-queen', 'bk': 'black-king'
            },
            "royal": {
                'wp': 'white-bpawn', 'wr': 'white-rook4', 'wn': 'white-rknight',
                'wb': 'white-archbis', 'wq': 'white-rqueen', 'wk': 'white-nrking',
                'bp': 'black-bpawn', 'br': 'black-rook4', 'bn': 'black-rknight',
                'bb': 'black-archbis', 'bq': 'black-rqueen', 'bk': 'black-nrking'
            }
        }
        
        # Try current style first, then fallback to others
        style_order = [self.current_piece_style]
        for style in ["modern", "traditional", "royal"]:
            if style not in style_order:
                style_order.append(style)
        
        # Try each style until we find complete sets
        for style_name in style_order:
            if style_name not in piece_styles:
                continue
                
            style = piece_styles[style_name]
            pieces_found = 0
            temp_pieces = {}
            
            for piece_code, filename_base in style.items():
                # Try PNG first, then SVG as fallback
                for extension in ['.png', '.svg']:
                    filepath = os.path.join(assets_path, filename_base + extension)
                    
                    if os.path.exists(filepath):
                        try:
                            # Load PNG or SVG
                            if extension == '.png':
                                temp_pieces[piece_code] = self.load_png_piece(filepath, piece_size)
                                pieces_found += 1
                                break
                            elif extension == '.svg':
                                temp_pieces[piece_code] = self.load_svg_piece(filepath, piece_size)
                                pieces_found += 1
                                break
                        except Exception as e:
                            print(f"Warning: Could not load {filename_base}{extension}: {e}")
                            continue
            
            # If we found most pieces for this style, use it
            if pieces_found >= 10:  # At least 10 out of 12 pieces
                pieces.update(temp_pieces)
                print(f"✅ Loaded {pieces_found} '{style_name}' piece images from assets")
                break
        
        # Fill in missing pieces with generated ones
        all_pieces = ['wp', 'wr', 'wn', 'wb', 'wq', 'wk', 'bp', 'br', 'bn', 'bb', 'bq', 'bk']
        missing_pieces = 0
        for piece_code in all_pieces:
            if piece_code not in pieces:
                pieces[piece_code] = self.create_professional_piece(piece_code, piece_size)
                missing_pieces += 1
        
        if missing_pieces > 0:
            print(f"📝 Generated {missing_pieces} missing pieces")
        
        return pieces
    
    def load_ui_icons(self) -> Dict[str, pygame.Surface]:
        """Load UI icons from assets or create fallbacks"""
        icons = {}
        icons_dir = os.path.join(os.path.dirname(__file__), '..', 'assets', 'icons')
        
        icon_names = ['new_game', 'settings', 'themes', 'pieces', 'stats', 'help', 'quit']
        
        for icon_name in icon_names:
            icon_path = os.path.join(icons_dir, f'{icon_name}.png')
            if os.path.exists(icon_path):
                try:
                    icon = pygame.image.load(icon_path).convert_alpha()
                    icons[icon_name] = pygame.transform.smoothscale(icon, (20, 20))
                except:
                    icons[icon_name] = self.create_fallback_ui_icon(icon_name)
            else:
                icons[icon_name] = self.create_fallback_ui_icon(icon_name)
        
        print(f"✅ Loaded {len(icons)} UI icons")
        return icons
    
    def create_fallback_ui_icon(self, icon_name: str) -> pygame.Surface:
        """Create fallback UI icon"""
        size = 20
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        color = (100, 150, 255)
        
        if icon_name == 'new_game':
            # Refresh arrow
            pygame.draw.arc(surface, color, (2, 2, size-4, size-4), 0.5, 5.5, 2)
            pygame.draw.polygon(surface, color, [(size-4, 4), (size-2, 2), (size-2, 8)])
        elif icon_name == 'settings':
            # Gear
            center = size // 2
            pygame.draw.circle(surface, color, (center, center), 3, 2)
            for i in range(8):
                angle = i * 45 * 3.14159 / 180
                x = center + 6 * pygame.math.cos(angle)
                y = center + 6 * pygame.math.sin(angle)
                pygame.draw.circle(surface, color, (int(x), int(y)), 1)
        elif icon_name == 'themes':
            # Palette
            pygame.draw.circle(surface, color, (size//2, size//2), size//3, 2)
            pygame.draw.circle(surface, (255, 100, 100), (6, 6), 2)
            pygame.draw.circle(surface, (100, 255, 100), (14, 6), 2)
            pygame.draw.circle(surface, (100, 100, 255), (6, 14), 2)
        elif icon_name == 'pieces':
            # Chess piece crown
            pygame.draw.polygon(surface, color, [(4, 16), (16, 16), (14, 8), (10, 12), (6, 8)])
        elif icon_name == 'stats':
            # Bar chart
            pygame.draw.rect(surface, color, (3, 12, 2, 6))
            pygame.draw.rect(surface, color, (7, 8, 2, 10))
            pygame.draw.rect(surface, color, (11, 10, 2, 8))
            pygame.draw.rect(surface, color, (15, 6, 2, 12))
        elif icon_name == 'help':
            # Question mark
            pygame.draw.circle(surface, color, (size//2, size//2), size//3, 2)
            font = pygame.font.Font(None, 14)
            text = font.render("?", True, color)
            surface.blit(text, (size//2 - 3, size//2 - 5))
        elif icon_name == 'quit':
            # X mark
            pygame.draw.line(surface, (255, 100, 100), (4, 4), (size-4, size-4), 2)
            pygame.draw.line(surface, (255, 100, 100), (size-4, 4), (4, size-4), 2)
        else:
            # Default circle
            pygame.draw.circle(surface, color, (size//2, size//2), size//3, 2)
        
        return surface
    
    def update_performance(self, dt: float):
        """Update performance metrics and smooth animations"""
        import time
        current_time = time.time()
        
        # Update FPS counter
        self.fps_counter += 1
        if current_time - self.fps_timer >= 1.0:
            self.current_fps = self.fps_counter / (current_time - self.fps_timer)
            self.fps_counter = 0
            self.fps_timer = current_time
        
        # Update smooth transitions
        for key, transition in list(self.smooth_transitions.items()):
            transition['current'] += (transition['target'] - transition['current']) * transition['speed'] * dt
            if abs(transition['target'] - transition['current']) < 0.01:
                transition['current'] = transition['target']
                if transition.get('remove_when_complete'):
                    del self.smooth_transitions[key]
    
    def draw_fps_counter(self, x: int = None, y: int = None):
        """Draw FPS counter for performance monitoring"""
        if x is None:
            x = self.width - 100
        if y is None:
            y = 10
        
        fps_text = f"FPS: {self.current_fps:.1f}"
        
        # Color based on performance
        if self.current_fps >= 55:
            color = (0, 255, 0)  # Green - Excellent
        elif self.current_fps >= 45:
            color = (255, 255, 0)  # Yellow - Good
        elif self.current_fps >= 30:
            color = (255, 165, 0)  # Orange - OK
        else:
            color = (255, 0, 0)  # Red - Poor
        
        # Draw background
        bg_rect = pygame.Rect(x - 5, y - 2, 85, 18)
        pygame.draw.rect(self.screen, (0, 0, 0, 120), bg_rect, border_radius=3)
        
        # Draw FPS text
        font = self.fonts['small']
        text_surface, _ = font.render(fps_text, color)
        self.screen.blit(text_surface, (x, y))
    
    def add_smooth_transition(self, key: str, start: float, target: float, speed: float = 5.0):
        """Add a smooth transition animation"""
        self.smooth_transitions[key] = {
            'current': start,
            'target': target,
            'speed': speed,
            'remove_when_complete': True
        }
    
    def get_transition_value(self, key: str, default: float = 0.0) -> float:
        """Get current value of a smooth transition"""
        return self.smooth_transitions.get(key, {}).get('current', default)
    
    def load_svg_piece(self, filepath: str, size: int) -> pygame.Surface:
        """Load SVG piece with simplified approach for Windows compatibility"""
        try:
            # Try with pygame's built-in SVG support first (if available)
            if hasattr(pygame, 'svg'):
                surface = pygame.svg.load(filepath)
                return pygame.transform.smoothscale(surface, (size, size))
            
            # Try with cairosvg if available
            import cairosvg  # type: ignore
            from PIL import Image
            import io
            
            # Convert SVG to PNG in memory with high quality
            png_data = cairosvg.svg2png(
                url=filepath, 
                output_width=size, 
                output_height=size,
                background_color='transparent'
            )
            
            # Load into PIL and then pygame
            pil_image = Image.open(io.BytesIO(png_data)).convert("RGBA")
            mode = pil_image.mode
            size_tuple = pil_image.size
            data = pil_image.tobytes()
            
            surface = pygame.image.fromstring(data, size_tuple, mode)
            return surface
            
        except ImportError:
            print("SVG support not available, using generated pieces")
            raise Exception("SVG libraries not available")
        except Exception as e:
            print(f"Error loading SVG {filepath}: {e}")
            raise Exception(f"Could not load SVG: {e}")
    
    def load_png_piece(self, filepath: str, size: int) -> pygame.Surface:
        """Load PNG piece with high quality scaling"""
        try:
            image = pygame.image.load(filepath).convert_alpha()
            return pygame.transform.smoothscale(image, (size, size))
        except Exception as e:
            print(f"Error loading PNG {filepath}: {e}")
            raise Exception(f"Could not load PNG: {e}")
    
    def create_professional_piece(self, piece_code: str, size: int) -> pygame.Surface:
        """Create beautiful professional chess piece icons"""
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        color = piece_code[0]  # 'w' or 'b'
        piece_type = piece_code[1]  # piece type
        
        # Colors
        if color == 'w':
            main_color = (248, 248, 248)
            shadow_color = (180, 180, 180)
            outline_color = (120, 120, 120)
        else:
            main_color = (40, 40, 40)
            shadow_color = (20, 20, 20)
            outline_color = (80, 80, 80)
        
        center = size // 2
        
        # Draw shadow first
        shadow_offset = 3
        self.draw_piece_shape(surface, piece_type, center + shadow_offset, center + shadow_offset, 
                             size, shadow_color, is_shadow=True)
        
        # Draw main piece
        self.draw_piece_shape(surface, piece_type, center, center, size, main_color)
        
        # Draw outline
        self.draw_piece_outline(surface, piece_type, center, center, size, outline_color)
        
        # Add subtle gradient
        self.add_piece_gradient(surface, color == 'w', size)
        
        return surface
    
    def draw_piece_shape(self, surface: pygame.Surface, piece_type: str, 
                        cx: int, cy: int, size: int, color: Tuple[int, int, int], 
                        is_shadow: bool = False):
        """Draw the shape of a chess piece"""
        scale = 0.7 if is_shadow else 0.8
        base_size = int(size * scale)
        
        if piece_type == 'p':  # Pawn
            # Body
            pygame.draw.circle(surface, color, (cx, cy - base_size//4), base_size//3)
            # Base
            pygame.draw.ellipse(surface, color, 
                              (cx - base_size//3, cy + base_size//6, 
                               base_size*2//3, base_size//4))
        
        elif piece_type == 'r':  # Rook
            # Castle shape
            rect_width = base_size//2
            rect_height = base_size//2
            pygame.draw.rect(surface, color, 
                           (cx - rect_width//2, cy - rect_height//2, rect_width, rect_height))
            # Battlements
            for i in range(3):
                x = cx - rect_width//2 + i * rect_width//3
                pygame.draw.rect(surface, color, (x, cy - rect_height//2 - base_size//8, 
                                                rect_width//6, base_size//8))
        
        elif piece_type == 'n':  # Knight
            # Horse head shape
            points = [
                (cx - base_size//3, cy + base_size//4),
                (cx - base_size//4, cy - base_size//4),
                (cx, cy - base_size//3),
                (cx + base_size//4, cy - base_size//6),
                (cx + base_size//3, cy + base_size//8),
                (cx + base_size//6, cy + base_size//4)
            ]
            pygame.draw.polygon(surface, color, points)
        
        elif piece_type == 'b':  # Bishop
            # Mitre shape
            pygame.draw.circle(surface, color, (cx, cy - base_size//4), base_size//4)
            pygame.draw.polygon(surface, color, [
                (cx - base_size//4, cy),
                (cx + base_size//4, cy),
                (cx, cy - base_size//2)
            ])
            # Base
            pygame.draw.ellipse(surface, color, 
                              (cx - base_size//3, cy + base_size//8, 
                               base_size*2//3, base_size//6))
        
        elif piece_type == 'q':  # Queen
            # Crown with multiple points
            pygame.draw.circle(surface, color, (cx, cy), base_size//3)
            # Crown points
            for i in range(5):
                angle = i * 72 - 90  # Start from top
                point_x = cx + int(base_size//2.5 * math.cos(math.radians(angle)))
                point_y = cy + int(base_size//2.5 * math.sin(math.radians(angle)))
                pygame.draw.circle(surface, color, (point_x, point_y), base_size//12)
        
        elif piece_type == 'k':  # King
            # Crown with cross
            pygame.draw.circle(surface, color, (cx, cy), base_size//3)
            # Cross on top
            cross_size = base_size//6
            pygame.draw.rect(surface, color, 
                           (cx - cross_size//4, cy - base_size//2, cross_size//2, cross_size))
            pygame.draw.rect(surface, color, 
                           (cx - cross_size//2, cy - base_size//2 + cross_size//3, cross_size, cross_size//2))
    
    def draw_piece_outline(self, surface: pygame.Surface, piece_type: str, 
                          cx: int, cy: int, size: int, color: Tuple[int, int, int]):
        """Draw outline for pieces for better definition"""
        # This would add subtle outlines to make pieces more defined
        pass
    
    def add_piece_gradient(self, surface: pygame.Surface, is_white: bool, size: int):
        """Add subtle gradient effect to pieces"""
        gradient_surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        if is_white:
            # Subtle light gradient
            for y in range(size):
                alpha = int(30 * (1 - y / size))
                color = (255, 255, 255, alpha)
                pygame.draw.line(gradient_surface, color, (0, y), (size, y))
        else:
            # Subtle dark gradient
            for y in range(size):
                alpha = int(20 * (y / size))
                color = (0, 0, 0, alpha)
                pygame.draw.line(gradient_surface, color, (0, y), (size, y))
        
        surface.blit(gradient_surface, (0, 0), special_flags=pygame.BLEND_ALPHA_SDL2)
    
    def draw_professional_board(self, board: chess.Board):
        """Draw a beautiful professional chess board"""
        theme = self.get_theme()
        
        # Board background with shadow
        shadow_offset = 8
        shadow_rect = pygame.Rect(self.board_x + shadow_offset, self.board_y + shadow_offset, 
                                 self.board_size, self.board_size)
        pygame.draw.rect(self.screen, (0, 0, 0, 100), shadow_rect)
        
        # Main board
        board_rect = pygame.Rect(self.board_x, self.board_y, self.board_size, self.board_size)
        pygame.draw.rect(self.screen, theme.surface, board_rect)
        
        # Board border
        pygame.draw.rect(self.screen, theme.primary, board_rect, 4)
        
        # Draw squares
        for rank in range(8):
            for file in range(8):
                square = chess.square(file, 7 - rank)
                x = self.board_x + file * self.square_size
                y = self.board_y + rank * self.square_size
                
                # Determine square color
                is_light = (rank + file) % 2 == 0
                base_color = theme.board_light if is_light else theme.board_dark
                
                # Apply special highlighting
                if square == self.selected_square:
                    color = self.blend_colors(base_color, theme.accent, 0.4)
                elif square == self.hover_square:
                    color = self.blend_colors(base_color, theme.accent, 0.2)
                elif square in self.legal_moves:
                    color = self.blend_colors(base_color, theme.success, 0.3)
                elif self.last_move and square in [self.last_move.from_square, self.last_move.to_square]:
                    color = self.blend_colors(base_color, theme.warning, 0.3)
                else:
                    color = base_color
                
                # Draw square with gradient
                self.draw_gradient_square(x, y, self.square_size, color, is_light)
                
                # Draw piece if present
                piece = board.piece_at(square)
                if piece:
                    piece_code = ('w' if piece.color == chess.WHITE else 'b') + piece.symbol().lower()
                    if piece_code in self.piece_icons:
                        piece_surface = self.piece_icons[piece_code]
                        
                        # Center piece in square
                        piece_x = x + (self.square_size - piece_surface.get_width()) // 2
                        piece_y = y + (self.square_size - piece_surface.get_height()) // 2
                        
                        # Add hover effect
                        if square == self.hover_square:
                            piece_surface = self.add_glow_effect(piece_surface, theme.accent)
                        
                        self.screen.blit(piece_surface, (piece_x, piece_y))
        
        # Draw coordinates
        self.draw_board_coordinates()
        
        # Draw legal move indicators
        self.draw_move_indicators()
    
    def draw_gradient_square(self, x: int, y: int, size: int, color: Tuple[int, int, int], is_light: bool):
        """Draw a square with subtle gradient"""
        # Base color
        pygame.draw.rect(self.screen, color, (x, y, size, size))
        
        # Add subtle gradient overlay
        gradient_surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        if is_light:
            # Light squares get darker towards bottom-right
            for i in range(size):
                for j in range(size):
                    factor = (i + j) / (2 * size)
                    alpha = int(20 * factor)
                    gradient_surface.set_at((i, j), (0, 0, 0, alpha))
        else:
            # Dark squares get lighter towards top-left
            for i in range(size):
                for j in range(size):
                    factor = 1 - (i + j) / (2 * size)
                    alpha = int(15 * factor)
                    gradient_surface.set_at((i, j), (255, 255, 255, alpha))
        
        self.screen.blit(gradient_surface, (x, y))
    
    def draw_board_coordinates(self):
        """Draw file and rank labels"""
        theme = self.get_theme()
        font = self.fonts['caption']
        
        # Files (a-h)
        for file in range(8):
            letter = chr(ord('a') + file)
            x = self.board_x + file * self.square_size + self.square_size // 2
            y = self.board_y + self.board_size + 10
            
            text_surface, _ = font.render(letter, theme.text_secondary)
            text_rect = text_surface.get_rect(center=(x, y))
            self.screen.blit(text_surface, text_rect)
        
        # Ranks (1-8)
        for rank in range(8):
            number = str(8 - rank)
            x = self.board_x - 20
            y = self.board_y + rank * self.square_size + self.square_size // 2
            
            text_surface, _ = font.render(number, theme.text_secondary)
            text_rect = text_surface.get_rect(center=(x, y))
            self.screen.blit(text_surface, text_rect)
    
    def draw_move_indicators(self):
        """Draw beautiful move indicators"""
        theme = self.get_theme()
        
        for square in self.legal_moves:
            file = chess.square_file(square)
            rank = chess.square_rank(square)
            
            x = self.board_x + file * self.square_size + self.square_size // 2
            y = self.board_y + (7 - rank) * self.square_size + self.square_size // 2
            
            # Draw pulsing circle
            pulse = abs(math.sin(pygame.time.get_ticks() * 0.005)) * 0.3 + 0.7
            radius = int(self.square_size // 8 * pulse)
            
            # Outer glow
            for i in range(3):
                glow_radius = radius + i * 2
                alpha = int(100 / (i + 1))
                glow_color = (*theme.success, alpha)
                self.draw_circle_alpha(self.screen, glow_color, (x, y), glow_radius)
            
            # Main circle
            pygame.draw.circle(self.screen, theme.success, (x, y), radius)
            pygame.draw.circle(self.screen, theme.surface, (x, y), radius, 2)
    
    def draw_professional_sidebar(self, game_state):
        """Draw the professional game sidebar"""
        theme = self.get_theme()
        
        # Sidebar background with gradient
        sidebar_rect = pygame.Rect(self.sidebar_x, 0, self.sidebar_width, self.height)
        self.draw_gradient_rect(sidebar_rect, theme.surface, theme.background, vertical=True)
        
        # Sidebar border
        pygame.draw.line(self.screen, theme.primary, 
                        (self.sidebar_x, 0), (self.sidebar_x, self.height), 2)
        
        y_offset = 30
        x_padding = 20
        
        # Game title with icon
        title_y = y_offset
        self.draw_card(self.sidebar_x + x_padding, title_y, self.sidebar_width - 2*x_padding, 80,
                      "Chess Dice Game", "🏆", theme)
        y_offset += 100
        
        # Player information
        self.draw_player_info(self.sidebar_x + x_padding, y_offset, 
                             self.sidebar_width - 2*x_padding, game_state)
        y_offset += 120
        
        # Dice section
        self.draw_dice_section(self.sidebar_x + x_padding, y_offset,
                              self.sidebar_width - 2*x_padding, game_state)
        y_offset += 180
        
        # Game controls
        self.draw_game_controls(self.sidebar_x + x_padding, y_offset,
                               self.sidebar_width - 2*x_padding)
        y_offset += 200
        
        # Statistics
        self.draw_game_stats(self.sidebar_x + x_padding, y_offset,
                            self.sidebar_width - 2*x_padding, game_state)
    
    def draw_card(self, x: int, y: int, width: int, height: int, 
                  title: str, icon: str, theme: Theme, content: str = None):
        """Draw a beautiful card component"""
        card_rect = pygame.Rect(x, y, width, height)
        
        # Card shadow
        shadow_rect = pygame.Rect(x + 4, y + 4, width, height)
        self.draw_rounded_rect(self.screen, (0, 0, 0, 50), shadow_rect, 12)
        
        # Card background
        self.draw_rounded_rect(self.screen, theme.surface, card_rect, 12)
        
        # Card border
        self.draw_rounded_rect_outline(self.screen, theme.primary, card_rect, 12, 2)
        
        # Title with icon
        title_font = self.fonts['subheading']
        icon_font = self.fonts['icon']
        
        # Icon
        icon_surface, _ = icon_font.render(icon, theme.accent)
        icon_x = x + 20
        icon_y = y + 20
        self.screen.blit(icon_surface, (icon_x, icon_y))
        
        # Title
        title_surface, _ = title_font.render(title, theme.text_primary)
        title_x = icon_x + 40
        title_y = y + 25
        self.screen.blit(title_surface, (title_x, title_y))
        
        # Content if provided
        if content:
            content_font = self.fonts['body']
            content_surface, _ = content_font.render(content, theme.text_secondary)
            content_y = y + 55
            self.screen.blit(content_surface, (x + 20, content_y))
    
    def draw_professional_button(self, x: int, y: int, width: int, height: int,
                                text: str, style: str = "primary", icon: str = None,
                                hovered: bool = False, disabled: bool = False) -> pygame.Rect:
        """Draw a professional button with hover effects"""
        theme = self.get_theme()
        button_rect = pygame.Rect(x, y, width, height)
        
        # Button colors based on style and state
        if disabled:
            bg_color = theme.secondary
            text_color = theme.text_secondary
        elif style == "primary":
            bg_color = theme.accent if hovered else theme.primary
            text_color = theme.text_primary
        elif style == "success":
            bg_color = self.lighten_color(theme.success, 20) if hovered else theme.success
            text_color = theme.text_primary
        elif style == "warning":
            bg_color = self.lighten_color(theme.warning, 20) if hovered else theme.warning
            text_color = theme.text_primary
        elif style == "error":
            bg_color = self.lighten_color(theme.error, 20) if hovered else theme.error
            text_color = theme.text_primary
        else:
            bg_color = theme.surface if hovered else theme.background
            text_color = theme.text_primary
        
        # Button shadow
        if not disabled:
            shadow_rect = pygame.Rect(x + 2, y + 2, width, height)
            self.draw_rounded_rect(self.screen, (0, 0, 0, 100), shadow_rect, 6)
        
        # Button background
        self.draw_rounded_rect(self.screen, bg_color, button_rect, 6)
        
        # Button border
        border_color = theme.accent if hovered else theme.primary
        self.draw_rounded_rect_outline(self.screen, border_color, button_rect, 6, 2)
        
        # Button content
        font = self.fonts['body_bold']
        
        # Calculate text position
        text_surface, text_rect = font.render(text, text_color)
        
        if icon and icon in self.ui_icons:
            # Use UI icon
            icon_surface = self.ui_icons[icon]
            icon_rect = icon_surface.get_rect()
            
            # Center icon and text together
            total_width = icon_rect.width + 10 + text_rect.width
            start_x = x + (width - total_width) // 2
            
            icon_y = y + (height - icon_rect.height) // 2
            text_y = y + (height - text_rect.height) // 2
            
            self.screen.blit(icon_surface, (start_x, icon_y))
            self.screen.blit(text_surface, (start_x + icon_rect.width + 10, text_y))
        elif icon:
            # Fallback to text icon
            icon_font = self.fonts['icon']
            icon_surface, icon_rect = icon_font.render(icon, text_color)
            
            # Center icon and text together
            total_width = icon_rect.width + 10 + text_rect.width
            start_x = x + (width - total_width) // 2
            
            icon_y = y + (height - icon_rect.height) // 2
            text_y = y + (height - text_rect.height) // 2
            
            self.screen.blit(icon_surface, (start_x, icon_y))
            self.screen.blit(text_surface, (start_x + icon_rect.width + 10, text_y))
        else:
            text_x = x + (width - text_rect.width) // 2
            text_y = y + (height - text_rect.height) // 2
            self.screen.blit(text_surface, (text_x, text_y))
        
        return button_rect
    
    def show_info_panel(self, title: str, content: str, panel_type: str = "info"):
        """Show an information panel overlay"""
        self.info_panel = {
            'title': title,
            'content': content,
            'type': panel_type,
            'created_time': pygame.time.get_ticks()
        }
        self.info_panel_timer = pygame.time.get_ticks()
    
    def draw_info_panel(self):
        """Draw the information panel overlay"""
        if not self.info_panel:
            return
            
        current_time = pygame.time.get_ticks()
        if current_time - self.info_panel_timer > self.info_panel_duration:
            self.info_panel = None
            return
            
        theme = self.get_theme()
        
        # Panel dimensions and position
        panel_width = min(600, self.width - 100)
        panel_height = min(400, self.height - 100)
        panel_x = (self.width - panel_width) // 2
        panel_y = (self.height - panel_height) // 2
        
        # Semi-transparent overlay
        overlay = pygame.Surface((self.width, self.height))
        overlay.set_alpha(150)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # Panel background
        panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        self.draw_rounded_rect(self.screen, theme.surface, panel_rect, 15)
        
        # Panel border
        border_color = theme.accent if self.info_panel['type'] == "success" else theme.primary
        self.draw_rounded_rect_outline(self.screen, border_color, panel_rect, 15, 3)
        
        # Title
        title_font = self.fonts['subtitle']
        title_surface, title_rect = title_font.render(self.info_panel['title'], theme.text_primary)
        title_x = panel_x + (panel_width - title_rect.width) // 2
        title_y = panel_y + 20
        self.screen.blit(title_surface, (title_x, title_y))
        
        # Content
        content_font = self.fonts['body']
        content_lines = self.info_panel['content'].split('\n')
        line_height = content_font.size + 5  # Use size instead of get_height()
        content_y = title_y + title_rect.height + 30
        
        for i, line in enumerate(content_lines):
            if content_y + (i * line_height) < panel_y + panel_height - 40:
                line_surface, _ = content_font.render(line, theme.text_secondary)
                line_x = panel_x + 30
                self.screen.blit(line_surface, (line_x, content_y + (i * line_height)))
        
        # Close button
        close_btn_width = 100
        close_btn_height = 35
        close_btn_x = panel_x + panel_width - close_btn_width - 20
        close_btn_y = panel_y + panel_height - close_btn_height - 20
        
        close_btn_rect = self.draw_professional_button(
            close_btn_x, close_btn_y, close_btn_width, close_btn_height,
            "Close", "primary", None
        )
        self.buttons['close_info_panel'] = close_btn_rect
    
    def show_stats_panel(self, stats: dict):
        """Show statistics in a professional panel"""
        content = f"""Games Played: {stats.get('games_played', 0)}
Games Won: {stats.get('games_won', 0)}
Games Lost: {stats.get('games_lost', 0)}
Games Drawn: {stats.get('games_drawn', 0)}

Total Moves Made: {stats.get('total_moves', 0)}
Average Move Time: {stats.get('average_move_time', 0):.2f}s

Current Session:
• FPS: {self.performance_data['fps']:.1f}
• Frame Time: {self.performance_data['frame_time']:.2f}ms
• Memory Usage: ~{self.performance_data.get('memory', 0):.1f}MB"""
        
        self.show_info_panel("📊 Game Statistics", content, "info")
    
    def show_settings_panel(self):
        """Show settings in a professional panel"""
        current_theme = self.get_theme()
        content = f"""Current Theme: {current_theme.name}
Piece Style: {self.current_piece_style.title()}
Board Size: {self.board_size}px
Animation Speed: Normal

Performance Settings:
• Target FPS: 60
• V-Sync: Enabled
• Hardware Acceleration: Auto

Audio Settings:
• Sound Effects: Enabled
• Volume: 100%

Display Settings:
• Resolution: {self.width}x{self.height}
• Fullscreen: Press F11 to toggle"""
        
        self.show_info_panel("⚙️ Game Settings", content, "info")
    
    def show_help_panel(self):
        """Show help information in a professional panel"""
        content = """Game Controls:
• Mouse: Click to select pieces and make moves
• R Key: Roll dice for piece type
• N Key: Start new game
• U Key: Undo last move
• T Key: Cycle through themes
• ESC: Return to main menu
• F11: Toggle fullscreen
• F1: Toggle FPS counter

Game Rules:
• Roll dice to determine which piece type to move
• Standard chess rules apply for piece movement
• Must move the rolled piece type if possible
• Game ends in checkmate, stalemate, or draw

Visual Features:
• Multiple themes available
• Three piece styles: Modern, Traditional, Royal
• Smooth animations and visual effects
• Real-time performance monitoring"""
        
        self.show_info_panel("❓ Help & Controls", content, "info")
    
    def show_theme_info(self, theme_name: str):
        """Show theme change confirmation"""
        content = f"""Theme successfully changed to: {theme_name}

Available Themes:
• Professional Dark
• Professional Light  
• Ocean Blue
• Forest Green
• Royal Purple
• Sunset Orange

Press 'T' key or click Themes button to cycle through all available themes."""
        
        self.show_info_panel("🎨 Theme Changed", content, "success")
    
    def draw_player_info(self, x: int, y: int, width: int, game_state):
        """Draw player information section"""
        theme = self.get_theme()
        
        # Current player indicator
        current_player = "White" if game_state.get('current_player') == chess.WHITE else "Black"
        player_color = "⚪" if game_state.get('current_player') == chess.WHITE else "⚫"
        
        self.draw_card(x, y, width, 100, f"{player_color} {current_player} to Move", "👤", theme)
        
        # Player stats if available
        if game_state.get('current_user'):
            user = game_state['current_user']
            stats_text = f"Rating: {user.get('rating', 'N/A')} | Games: {user.get('total_games', 0)}"
            
            stats_font = self.fonts['caption']
            stats_surface, _ = stats_font.render(stats_text, theme.text_secondary)
            self.screen.blit(stats_surface, (x + 20, y + 70))
    
    def draw_dice_section(self, x: int, y: int, width: int, game_state):
        """Draw dice control section with responsive design"""
        theme = self.get_theme()
        
        # Responsive card height
        card_height = max(150, int(self.height * 0.12))
        
        # Dice card
        self.draw_card(x, y, width, card_height, "Dice Control", "🎲", theme)
        
        # Current dice state
        current_piece = game_state.get('current_allowed_piece')
        dice_rolled = game_state.get('dice_rolled', False)
        
        dice_y = y + 60
        
        if dice_rolled and current_piece:
            # Show current piece with better formatting
            piece_text = f"Move: {current_piece.upper()}"
            piece_font = self.fonts['body_bold']
            piece_surface, _ = piece_font.render(piece_text, theme.text_primary)
            self.screen.blit(piece_surface, (x + 20, dice_y))
            
            # Draw piece icon with better positioning
            piece_icon = self.get_piece_unicode(current_piece)
            icon_font = self.fonts['title']
            icon_surface, icon_rect = icon_font.render(piece_icon, theme.accent)
            icon_x = x + width - icon_rect.width - 20
            icon_y = dice_y - 5
            self.screen.blit(icon_surface, (icon_x, icon_y))
        else:
            # Roll dice prompt with better styling
            prompt_font = self.fonts['body']
            prompt_surface, _ = prompt_font.render("Click to roll dice", theme.text_secondary)
            self.screen.blit(prompt_surface, (x + 20, dice_y))
        
        # Roll button with responsive sizing
        button_height = max(40, int(self.height * 0.03))
        button_y = dice_y + 45
        button_enabled = not dice_rolled and game_state.get('current_player') == chess.WHITE
        
        roll_button = self.draw_professional_button(
            x + 15, button_y, width - 30, button_height,
            "🎲 ROLL DICE" if not dice_rolled else "✅ ROLLED",
            "primary" if button_enabled else "secondary",
            "dice" if not dice_rolled else None,
            disabled=not button_enabled
        )
        
        # Store button for click detection
        self.buttons['roll_dice'] = roll_button if button_enabled else None
    
    def draw_game_controls(self, x: int, y: int, width: int):
        """Draw game control buttons with responsive sizing"""
        theme = self.get_theme()
        
        # Responsive button sizing
        min_button_height = 45
        button_height = max(min_button_height, int(self.height * 0.035))
        button_width = (width - 20) // 2  # Increased spacing
        spacing = 10
        
        # New Game button
        new_game_btn = self.draw_professional_button(
            x, y, button_width, button_height,
            "New Game", "success", "new_game"
        )
        self.buttons['new_game'] = new_game_btn
        
        # Settings button
        settings_btn = self.draw_professional_button(
            x + button_width + spacing, y, button_width, button_height,
            "Settings", "primary", "settings"
        )
        self.buttons['settings'] = settings_btn
        
        y += button_height + spacing
        
        # Theme button
        theme_btn = self.draw_professional_button(
            x, y, button_width, button_height,
            "Themes", "primary", "themes"
        )
        self.buttons['themes'] = theme_btn
        
        # Piece Style button
        piece_btn = self.draw_professional_button(
            x + button_width + spacing, y, button_width, button_height,
            f"{self.current_piece_style.title()}", "primary", "pieces"
        )
        self.buttons['piece_style'] = piece_btn
        
        y += button_height + spacing
        
        # Stats button (full width)
        stats_btn = self.draw_professional_button(
            x, y, width, button_height,
            "Statistics & Analytics", "primary", "stats"
        )
        self.buttons['stats'] = stats_btn
        
        y += button_height + spacing
        
        # Help button (full width)
        help_btn = self.draw_professional_button(
            x, y, width, button_height,
            "Help & Controls", "primary", "help"
        )
        self.buttons['help'] = help_btn
        
        y += button_height + spacing
        
        # Quit button (full width)
        quit_btn = self.draw_professional_button(
            x, y, width, button_height,
            "Quit Game", "error", "quit"
        )
        self.buttons['quit'] = quit_btn
    
    def draw_game_stats(self, x: int, y: int, width: int, game_state):
        """Draw game statistics with improved responsive design"""
        theme = self.get_theme()
        
        # Responsive card height
        card_height = max(140, int(self.height * 0.11))
        
        self.draw_card(x, y, width, card_height, "Game Statistics", "📈", theme)
        
        stats_y = y + 50
        font = self.fonts['caption']
        line_height = font.size + 8  # Use size instead of get_height()
        
        # Move count with better formatting
        move_count = len(game_state.get('move_stack', []))
        moves_text = f"Moves: {move_count:,}"
        moves_surface, _ = font.render(moves_text, theme.text_secondary)
        self.screen.blit(moves_surface, (x + 20, stats_y))
        
        # Game time with better formatting
        stats_y += line_height
        game_time = game_state.get('game_time', 0)
        time_text = f"Time: {self.format_time(game_time)}"
        time_surface, _ = font.render(time_text, theme.text_secondary)
        self.screen.blit(time_surface, (x + 20, stats_y))
        
        # Performance indicator
        stats_y += line_height
        fps_text = f"FPS: {self.performance_data['fps']:.0f}"
        fps_color = theme.success if self.performance_data['fps'] >= 55 else theme.warning
        fps_surface, _ = font.render(fps_text, fps_color)
        self.screen.blit(fps_surface, (x + 20, stats_y))
        
        # Check status with better positioning
        if game_state.get('in_check'):
            check_font = self.fonts['body_bold']
            check_surface, check_rect = check_font.render("⚠️ CHECK!", theme.error)
            check_x = x + width - check_rect.width - 20
            check_y = y + 55
            self.screen.blit(check_surface, (check_x, check_y))
    
    def draw_professional_header(self):
        """Draw the professional header bar"""
        theme = self.get_theme()
        
        header_rect = pygame.Rect(0, 0, self.width, self.header_height)
        self.draw_gradient_rect(header_rect, theme.primary, theme.secondary, vertical=False)
        
        # Title
        title_font = self.fonts['title']
        title_surface, _ = title_font.render("Chess Dice Game", theme.text_primary)
        self.screen.blit(title_surface, (30, 25))
        
        # Theme selector
        theme_x = self.width - 200
        theme_btn = self.draw_professional_button(
            theme_x, 20, 150, 40,
            f"Theme: {self.get_theme().name.split()[0]}",
            "primary", "🎨"
        )
        self.buttons['header_theme'] = theme_btn
    
    # Utility methods
    def blend_colors(self, color1: Tuple[int, int, int], 
                    color2: Tuple[int, int, int], factor: float) -> Tuple[int, int, int]:
        """Blend two colors"""
        return tuple(int(c1 * (1 - factor) + c2 * factor) for c1, c2 in zip(color1, color2))
    
    def lighten_color(self, color: Tuple[int, int, int], amount: int) -> Tuple[int, int, int]:
        """Lighten a color"""
        return tuple(min(255, c + amount) for c in color)
    
    def darken_color(self, color: Tuple[int, int, int], amount: int) -> Tuple[int, int, int]:
        """Darken a color"""
        return tuple(max(0, c - amount) for c in color)
    
    def draw_gradient_rect(self, rect: pygame.Rect, color1: Tuple[int, int, int], 
                          color2: Tuple[int, int, int], vertical: bool = True):
        """Draw a gradient rectangle"""
        gradient_surface = pygame.Surface(rect.size, pygame.SRCALPHA)
        
        if vertical:
            for y in range(rect.height):
                factor = y / rect.height
                color = self.blend_colors(color1, color2, factor)
                pygame.draw.line(gradient_surface, color, (0, y), (rect.width, y))
        else:
            for x in range(rect.width):
                factor = x / rect.width
                color = self.blend_colors(color1, color2, factor)
                pygame.draw.line(gradient_surface, color, (x, 0), (x, rect.height))
        
        self.screen.blit(gradient_surface, rect.topleft)
    
    def draw_rounded_rect(self, surface: pygame.Surface, color: Tuple[int, int, int], 
                         rect: pygame.Rect, radius: int):
        """Draw a rounded rectangle"""
        # For now, use regular rectangles - can be enhanced with proper rounded corners
        pygame.draw.rect(surface, color, rect)
    
    def draw_rounded_rect_outline(self, surface: pygame.Surface, color: Tuple[int, int, int],
                                 rect: pygame.Rect, radius: int, width: int):
        """Draw a rounded rectangle outline"""
        pygame.draw.rect(surface, color, rect, width)
    
    def draw_circle_alpha(self, surface: pygame.Surface, color: Tuple[int, int, int, int],
                         center: Tuple[int, int], radius: int):
        """Draw a circle with alpha"""
        temp_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(temp_surface, color, (radius, radius), radius)
        surface.blit(temp_surface, (center[0] - radius, center[1] - radius))
    
    def add_glow_effect(self, surface: pygame.Surface, glow_color: Tuple[int, int, int]) -> pygame.Surface:
        """Add glow effect to a surface"""
        # Create a slightly larger surface for the glow
        glow_surface = pygame.Surface((surface.get_width() + 10, surface.get_height() + 10), pygame.SRCALPHA)
        
        # Draw the original surface multiple times with offset for glow
        for offset in range(1, 6):
            alpha = 50 // offset
            glow_copy = surface.copy()
            glow_copy.fill((*glow_color, alpha), special_flags=pygame.BLEND_RGBA_MULT)
            
            for dx in range(-offset, offset + 1):
                for dy in range(-offset, offset + 1):
                    if dx * dx + dy * dy <= offset * offset:
                        glow_surface.blit(glow_copy, (5 + dx, 5 + dy))
        
        # Draw the original surface on top
        glow_surface.blit(surface, (5, 5))
        
        return glow_surface
    
    def get_piece_unicode(self, piece_type: str) -> str:
        """Get Unicode symbol for piece type"""
        symbols = {
            'pawn': '♟',
            'rook': '♜',
            'knight': '♞',
            'bishop': '♝',
            'queen': '♛',
            'king': '♚'
        }
        return symbols.get(piece_type, '?')
    
    def format_time(self, seconds: int) -> str:
        """Format time in MM:SS format"""
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def handle_click(self, pos: Tuple[int, int]) -> str:
        """Handle mouse clicks and return action"""
        # Check info panel close button first
        if self.info_panel and 'close_info_panel' in self.buttons:
            if self.buttons['close_info_panel'] and self.buttons['close_info_panel'].collidepoint(pos):
                self.info_panel = None
                return "close_info_panel"
        
        # Check other buttons
        for button_name, button_rect in self.buttons.items():
            if button_rect and button_rect.collidepoint(pos):
                return button_name
        
        # Check if click is on board
        if (self.board_x <= pos[0] <= self.board_x + self.board_size and
            self.board_y <= pos[1] <= self.board_y + self.board_size):
            return "board_click"
        
        return "none"
    
    def pixel_to_square(self, pos: Tuple[int, int]) -> Optional[int]:
        """Convert pixel position to chess square"""
        if (self.board_x <= pos[0] <= self.board_x + self.board_size and
            self.board_y <= pos[1] <= self.board_y + self.board_size):
            
            file = (pos[0] - self.board_x) // self.square_size
            rank = 7 - (pos[1] - self.board_y) // self.square_size
            
            if 0 <= file <= 7 and 0 <= rank <= 7:
                return chess.square(file, rank)
        
        return None
    
    def update_hover(self, pos: Tuple[int, int]):
        """Update hover state"""
        self.hover_square = self.pixel_to_square(pos)
    
    def render(self, game_state: Dict[str, Any]):
        """Render the complete professional UI"""
        theme = self.get_theme()
        
        # Clear screen with gradient background
        bg_gradient = pygame.Rect(0, 0, self.width, self.height)
        self.draw_gradient_rect(bg_gradient, theme.background, 
                               self.darken_color(theme.background, 20), vertical=True)
        
        # Draw header
        self.draw_professional_header()
        
        # Draw board
        if 'board' in game_state:
            self.draw_professional_board(game_state['board'])
        
        # Draw sidebar
        self.draw_professional_sidebar(game_state)
        
        # Draw info panel if active
        self.draw_info_panel()
        
        # Update display
        pygame.display.flip()
