"""
Professional Chess Dice Game - Main Application
God-level professional chess game with perfect UI and flawless logic
"""

import pygame
import sys
import os
import time
from typing import Optional, Dict, Any

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.professional_chess_ui import ProfessionalChessUI, UIState
from src.enhanced_chess_engine import EnhancedChessEngine, GameMode, GameState

class ProfessionalChessGame:
    """Main application class for the professional chess game"""
    
    def __init__(self):
        # Initialize pygame
        pygame.init()
        pygame.mixer.init()
        
        # Create UI and engine
        self.ui = ProfessionalChessUI(1400, 900)
        self.engine = EnhancedChessEngine()
        
        # Game state
        self.running = True
        self.clock = pygame.time.Clock()
        self.current_user = None
        self.last_frame_time = time.time()
        
        # Performance monitoring
        self.show_fps = True  # Press F1 to toggle
        
        # Load sounds
        self.load_sounds()
        
        # Show welcome message
        print("🎉 Professional Chess Dice Game Started!")
        print("=" * 50)
        
    def load_sounds(self):
        """Load game sounds"""
        try:
            self.sounds = {
                'move': self.create_sound_effect(440, 0.1),
                'capture': self.create_sound_effect(880, 0.15), 
                'check': self.create_sound_effect(660, 0.2),
                'dice_roll': self.create_sound_effect(330, 0.1),
                'button_click': self.create_sound_effect(550, 0.05),
                'game_end': self.create_sound_effect(220, 0.3)
            }
        except:
            self.sounds = {}
    
    def create_sound_effect(self, frequency: int, duration: float) -> pygame.mixer.Sound:
        """Create a simple sound effect"""
        sample_rate = 22050
        frames = int(duration * sample_rate)
        arr = []
        
        for i in range(frames):
            wave = 4096 * pygame.math.sin(frequency * 2 * pygame.math.pi * i / sample_rate)
            arr.append([int(wave), int(wave)])
        
        sound = pygame.sndarray.make_sound(pygame.array.array('i', arr))
        return sound
    
    def play_sound(self, sound_name: str):
        """Play a sound effect"""
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass
    
    def run(self):
        """Run the main application"""
        try:
            self.show_main_menu()
        except KeyboardInterrupt:
            print("\\nGame interrupted by user")
        except Exception as e:
            print(f"Error during game execution: {e}")
        finally:
            pygame.quit()
            print("Thanks for playing Professional Chess Dice Game!")

    def show_main_menu(self):
        """Show the main menu"""
        self.ui.ui_state = UIState.MENU
        
        while self.running and self.ui.ui_state == UIState.MENU:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F1:  # Toggle FPS counter
                        self.show_fps = not self.show_fps
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                    
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        action = self.handle_menu_click(event.pos)
                        if action:
                            self.play_sound('button_click')
                            self.handle_menu_action(action)
                
                elif event.type == pygame.MOUSEMOTION:
                    self.ui.update_hover(event.pos)
            
            # Render menu
            self.render_menu()
            
            # Draw FPS counter if enabled
            if self.show_fps:
                self.ui.draw_fps_counter()
            
            # Update performance and maintain smooth FPS
            current_time = time.time()
            delta_time = current_time - self.last_frame_time
            self.last_frame_time = current_time
            self.ui.update_performance(delta_time)
            
            self.clock.tick(60)

    def render_menu(self):
        """Render the main menu"""
        theme = self.ui.get_theme()
        
        # Enhanced background with subtle animation
        self.draw_animated_background(theme)
        
        # Center content
        center_x = self.ui.width // 2
        center_y = self.ui.height // 2
        
        # Title
        title_font = self.ui.fonts['title']
        title_text = "Chess Dice Game"
        title_surface, title_rect = title_font.render(title_text, theme.text_primary)
        title_x = center_x - title_rect.width // 2
        title_y = center_y - 200
        self.ui.screen.blit(title_surface, (title_x, title_y))
        
        # Subtitle
        subtitle_font = self.ui.fonts['heading']
        subtitle_text = "Professional Edition"
        subtitle_surface, subtitle_rect = subtitle_font.render(subtitle_text, theme.accent)
        subtitle_x = center_x - subtitle_rect.width // 2
        subtitle_y = title_y + 50
        self.ui.screen.blit(subtitle_surface, (subtitle_x, subtitle_y))
        
        # Menu buttons
        button_width = 300
        button_height = 60
        button_spacing = 20
        
        start_y = center_y - 100
        
        # Single Player button
        single_btn = self.ui.draw_professional_button(
            center_x - button_width // 2, start_y,
            button_width, button_height,
            "🎮 Single Player", "primary", "🎮"
        )
        self.ui.buttons['single_player'] = single_btn
        
        # VS AI button
        ai_btn = self.ui.draw_professional_button(
            center_x - button_width // 2, start_y + button_height + button_spacing,
            button_width, button_height,
            "🤖 Play vs AI", "success", "🤖"
        )
        self.ui.buttons['vs_ai'] = ai_btn
        
        # Two Player button
        two_player_btn = self.ui.draw_professional_button(
            center_x - button_width // 2, start_y + 2 * (button_height + button_spacing),
            button_width, button_height,
            "👥 Two Players", "primary", "👥"
        )
        self.ui.buttons['two_player'] = two_player_btn
        
        # Settings button
        settings_btn = self.ui.draw_professional_button(
            center_x - button_width // 2, start_y + 3 * (button_height + button_spacing),
            button_width, button_height,
            "⚙️ Settings", "secondary", "⚙️"
        )
        self.ui.buttons['settings'] = settings_btn
        
        # Quit button
        quit_btn = self.ui.draw_professional_button(
            center_x - button_width // 2, start_y + 4 * (button_height + button_spacing),
            button_width, button_height,
            "❌ Quit", "error", "❌"
        )
        self.ui.buttons['quit'] = quit_btn
        
        pygame.display.flip()
    
    def draw_animated_background(self, theme):
        """Draw animated background with subtle effects"""
        # Base background
        bg_rect = pygame.Rect(0, 0, self.ui.width, self.ui.height)
        self.ui.draw_gradient_rect(bg_rect, theme.background, 
                                  self.ui.darken_color(theme.background, 30))
        
        # Add subtle animated lines
        import math
        current_time = time.time()
        for i in range(0, self.ui.width + 200, 100):
            x = (i + current_time * 20) % (self.ui.width + 200) - 100
            alpha = int(15 + 10 * math.sin(current_time + i * 0.01))
            
            # Create animated line
            line_surf = pygame.Surface((2, self.ui.height), pygame.SRCALPHA)
            line_color = (*theme.primary[:3], alpha)
            line_surf.fill(line_color)
            self.ui.screen.blit(line_surf, (x, 0))

    def handle_menu_click(self, pos) -> Optional[str]:
        """Handle menu clicks"""
        for button_name, button_rect in self.ui.buttons.items():
            if button_rect and button_rect.collidepoint(pos):
                return button_name
        return None

    def handle_menu_action(self, action: str):
        """Handle menu actions"""
        if action == "single_player":
            self.start_game(GameMode.SINGLE_PLAYER)
        elif action == "vs_ai":
            self.start_game(GameMode.VS_AI)
        elif action == "two_player":
            self.start_game(GameMode.TWO_PLAYER)
        elif action == "settings":
            self.show_settings()
        elif action == "quit":
            self.running = False

    def start_game(self, mode: GameMode):
        """Start a new game"""
        self.engine.start_new_game(mode)
        self.ui.ui_state = UIState.GAME
        self.ui.selected_square = None
        self.ui.legal_moves = []
        self.ui.last_move = None
        
        self.play_sound('game_end')  # Use as game start sound
        self.game_loop()

    def game_loop(self):
        """Main game loop"""
        while self.running and self.ui.ui_state == UIState.GAME:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    
                elif event.type == pygame.VIDEORESIZE:
                    self.ui.width, self.ui.height = event.size
                    self.ui.screen = pygame.display.set_mode((self.ui.width, self.ui.height), pygame.RESIZABLE)
                    
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        self.handle_game_click(event.pos)
                        
                elif event.type == pygame.MOUSEMOTION:
                    self.ui.update_hover(event.pos)
                    
                elif event.type == pygame.KEYDOWN:
                    self.handle_game_key(event.key)
            
            # Update engine
            if self.engine.game_state == GameState.PLAYING:
                # Update UI state from engine
                game_state = self.engine.get_game_state_dict()
                self.ui.selected_square = game_state.get('selected_square')
                self.ui.legal_moves = [move.to_square for move in game_state.get('legal_moves', [])]
                
                if game_state.get('move_history'):
                    last_move_info = game_state['move_history'][-1]
                    self.ui.last_move = last_move_info.move
            
            # Render game
            self.render_game()
            self.clock.tick(60)
            
            # Check if game ended
            if self.engine.game_state == GameState.GAME_OVER:
                self.handle_game_end()

    def handle_game_click(self, pos):
        """Handle game clicks"""
        action = self.ui.handle_click(pos)
        
        if action == "board_click":
            square = self.ui.pixel_to_square(pos)
            if square is not None:
                success = self.engine.select_square(square)
                if success:
                    # Play appropriate sound
                    if self.engine.move_history and self.engine.board.is_capture(self.engine.move_history[-1].move):
                        self.play_sound('capture')
                    else:
                        self.play_sound('move')
                        
                    if self.engine.board.is_check():
                        self.play_sound('check')
                        
        elif action == "roll_dice":
            if not self.engine.dice_rolled_this_turn:
                self.engine.roll_dice()
                self.play_sound('dice_roll')
                
        elif action == "new_game":
            self.engine.start_new_game(self.engine.game_mode)
            self.play_sound('game_end')
            
        elif action == "quit":
            self.ui.ui_state = UIState.MENU
            
        elif action == "piece_style":
            self.ui.cycle_piece_style()
            self.play_sound('button_click')
            
        elif action in ["settings", "themes", "stats", "help"]:
            self.play_sound('button_click')
            self.handle_ui_action(action)

    def handle_game_key(self, key):
        """Handle keyboard input during game"""
        if key == pygame.K_r:  # Roll dice
            if not self.engine.dice_rolled_this_turn:
                self.engine.roll_dice()
                self.play_sound('dice_roll')
                
        elif key == pygame.K_n:  # New game
            self.engine.start_new_game(self.engine.game_mode)
            self.play_sound('game_end')
            
        elif key == pygame.K_u:  # Undo
            if self.engine.undo_move():
                self.play_sound('move')
                
        elif key == pygame.K_ESCAPE:  # Back to menu
            self.ui.ui_state = UIState.MENU
            
        elif key == pygame.K_t:  # Themes
            self.show_theme_selector()
            
        elif key == pygame.K_p:  # Cycle piece styles
            self.ui.cycle_piece_style()
            self.play_sound('menu_select')
            
        elif key == pygame.K_F11:  # Fullscreen
            pygame.display.toggle_fullscreen()

    def render_game(self):
        """Render the game"""
        game_state = self.engine.get_game_state_dict()
        self.ui.render(game_state)

    def handle_game_end(self):
        """Handle game end"""
        self.play_sound('game_end')
        
        # Show game result
        result = self.engine.game_result
        result_text = {
            'white_wins': "White Wins!",
            'black_wins': "Black Wins!",
            'draw': "Draw!",
            'stalemate': "Stalemate!",
            'insufficient_material': "Draw - Insufficient Material!"
        }.get(result.value, "Game Over!")
        
        print(f"Game Result: {result_text}")
        
        # Wait a moment then return to menu
        pygame.time.wait(3000)
        self.ui.ui_state = UIState.MENU

    def handle_ui_action(self, action: str):
        """Handle UI actions with proper visual feedback"""
        if action == "themes":
            self.show_theme_selector()
        elif action == "settings":
            self.show_settings()
        elif action == "stats":
            self.show_stats()
        elif action == "help":
            self.show_help()

    def show_theme_selector(self):
        """Show theme selection with visual feedback"""
        current_idx = list(self.ui.themes.keys()).index(self.ui.current_theme)
        theme_names = list(self.ui.themes.keys())
        
        # Cycle to next theme
        next_idx = (current_idx + 1) % len(theme_names)
        self.ui.current_theme = theme_names[next_idx]
        
        # Show theme info panel instead of console output
        self.ui.show_theme_info(self.ui.get_theme().name)

    def show_settings(self):
        """Show settings panel instead of console output"""
        self.ui.show_settings_panel()

    def show_stats(self):
        """Show statistics panel instead of console output"""
        self.ui.show_stats_panel(self.engine.stats)

    def show_help(self):
        """Show help panel instead of console output"""
        self.ui.show_help_panel()

def main():
    """Main entry point"""
    print("🎮 Starting Professional Chess Dice Game...")
    
    try:
        game = ProfessionalChessGame()
        game.run()
    except Exception as e:
        print(f"Failed to start game: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
