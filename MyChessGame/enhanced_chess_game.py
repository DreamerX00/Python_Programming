"""
Optimized Professional Chess Game with Smooth Animations
Enhanced performance, beautiful icons, and 60+ FPS gameplay
"""

import pygame
import sys
import os
import time
from typing import Optional, Dict, Any, Tuple

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import the enhanced UI instead of the old one
try:
    from src.enhanced_ui import EnhancedProfessionalUI
    ENHANCED_UI = True
    print("✅ Using Enhanced UI with smooth animations")
except ImportError:
    from src.professional_chess_ui import ProfessionalChessUI
    ENHANCED_UI = False
    print("⚠️ Falling back to standard UI")

from src.enhanced_chess_engine import EnhancedChessEngine, GameMode, GameState

class OptimizedChessGame:
    """Optimized chess game with enhanced performance and smooth UI"""
    
    def __init__(self):
        # Initialize pygame with optimizations
        pygame.init()
        pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
        pygame.mixer.init()
        
        # Create enhanced UI
        if ENHANCED_UI:
            self.ui = EnhancedProfessionalUI(1400, 900)
        else:
            self.ui = ProfessionalChessUI(1400, 900)
        
        self.engine = EnhancedChessEngine()
        
        # Performance optimizations
        self.clock = pygame.time.Clock()
        self.target_fps = 60
        self.vsync_enabled = True
        
        # Game state
        self.running = True
        self.current_user = None
        self.game_paused = False
        
        # Load optimized sounds
        self.load_optimized_sounds()
        
        # Performance tracking
        self.performance_stats = {
            'frame_times': [],
            'avg_fps': 60,
            'dropped_frames': 0
        }
        
        print("🚀 Optimized Professional Chess Game Initialized!")
        print("🎯 Target FPS: 60 | VSync: Enabled | Enhanced UI: Active")
        print("=" * 60)
        
    def load_optimized_sounds(self):
        """Load optimized sound effects"""
        try:
            # Create optimized sound effects
            self.sounds = {
                'move': self.create_optimized_sound(440, 0.08),
                'capture': self.create_optimized_sound(880, 0.12), 
                'check': self.create_optimized_sound(660, 0.15),
                'dice_roll': self.create_optimized_sound(330, 0.08),
                'button_click': self.create_optimized_sound(550, 0.04),
                'game_end': self.create_optimized_sound(220, 0.25),
                'notification': self.create_optimized_sound(800, 0.06)
            }
            print("🎵 Optimized sound system loaded")
        except Exception as e:
            print(f"⚠️ Sound system initialization failed: {e}")
            self.sounds = {}
    
    def create_optimized_sound(self, frequency: int, duration: float) -> pygame.mixer.Sound:
        """Create optimized sound effect with better performance"""
        sample_rate = 22050  # Lower sample rate for better performance
        frames = int(duration * sample_rate)
        arr = []
        
        # Create smoother waveform
        for i in range(frames):
            # Apply envelope for smoother sound
            envelope = 1.0 - (i / frames)  # Fade out
            wave_value = 2048 * envelope * pygame.math.sin(frequency * 2 * pygame.math.pi * i / sample_rate)
            arr.append([int(wave_value), int(wave_value)])
        
        sound = pygame.sndarray.make_sound(pygame.array.array('i', arr))
        sound.set_volume(0.3)  # Lower default volume
        return sound
    
    def play_sound(self, sound_name: str, volume: float = 1.0):
        """Play sound with volume control"""
        if sound_name in self.sounds:
            try:
                sound = self.sounds[sound_name]
                sound.set_volume(0.3 * volume)
                sound.play()
            except Exception:
                pass
    
    def update_performance_stats(self, frame_time: float):
        """Update performance statistics"""
        self.performance_stats['frame_times'].append(frame_time)
        
        # Keep only last 60 frames for averaging
        if len(self.performance_stats['frame_times']) > 60:
            self.performance_stats['frame_times'].pop(0)
        
        # Calculate average FPS
        if self.performance_stats['frame_times']:
            avg_frame_time = sum(self.performance_stats['frame_times']) / len(self.performance_stats['frame_times'])
            self.performance_stats['avg_fps'] = 1.0 / max(avg_frame_time, 0.001)
        
        # Count dropped frames (frame time > 20ms = below 50fps)
        if frame_time > 0.02:
            self.performance_stats['dropped_frames'] += 1
    
    def run(self):
        """Run the optimized game loop"""
        try:
            self.show_enhanced_main_menu()
        except KeyboardInterrupt:
            print("\\nGame interrupted by user")
        except Exception as e:
            print(f"❌ Error during game execution: {e}")
            import traceback
            traceback.print_exc()
        finally:
            pygame.quit()
            self.print_performance_summary()
            print("✨ Thanks for playing Enhanced Professional Chess!")

    def print_performance_summary(self):
        """Print performance statistics"""
        print("\\n📊 Performance Summary:")
        print(f"   Average FPS: {self.performance_stats['avg_fps']:.1f}")
        print(f"   Dropped Frames: {self.performance_stats['dropped_frames']}")
        print(f"   Target FPS: {self.target_fps}")

    def show_enhanced_main_menu(self):
        """Show enhanced main menu with smooth animations"""
        last_time = time.time()
        menu_animation_offset = 0
        
        while self.running:
            current_time = time.time()
            delta_time = current_time - last_time
            last_time = current_time
            
            # Update performance metrics
            self.update_performance_stats(delta_time)
            
            # Update UI animations if enhanced UI is available
            if ENHANCED_UI:
                self.ui.update_performance(delta_time)
            
            # Handle events
            mouse_pos = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        self.handle_menu_click(mouse_pos)
                        self.play_sound('button_click')
                        
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    elif event.key == pygame.K_F11:
                        # Toggle fullscreen
                        pygame.display.toggle_fullscreen()
                    elif event.key == pygame.K_F1:
                        # Toggle FPS display
                        if ENHANCED_UI:
                            self.ui.fps_display = not self.ui.fps_display
            
            # Don't render if performance is poor (adaptive rendering)
            if ENHANCED_UI and self.ui.optimize_rendering():
                self.clock.tick(30)  # Reduce to 30 FPS temporarily
                continue
            
            # Clear screen with theme background
            theme = self.ui.get_theme() if hasattr(self.ui, 'get_theme') else {"background": (18, 18, 24)}
            self.ui.screen.fill(theme["background"])
            
            # Draw animated background
            self.draw_animated_background(menu_animation_offset)
            menu_animation_offset += delta_time * 10  # Slow animation
            
            # Draw enhanced main menu
            self.draw_enhanced_main_menu(mouse_pos)
            
            # Draw FPS counter
            if ENHANCED_UI:
                self.ui.draw_fps_counter()
            
            # Draw particles
            if ENHANCED_UI:
                self.ui.animation_manager.draw_particles(self.ui.screen)
            
            # Update display
            pygame.display.flip()
            
            # Maintain target FPS
            self.clock.tick(self.target_fps)
    
    def draw_animated_background(self, offset: float):
        """Draw subtle animated background"""
        if not ENHANCED_UI:
            return
            
        theme = self.ui.get_theme()
        
        # Draw subtle moving gradient
        for i in range(0, self.ui.width + 100, 100):
            x = (i + offset * 20) % (self.ui.width + 100)
            alpha = int(20 + 10 * pygame.math.sin(offset + i * 0.01))
            
            # Create gradient line
            color = (*theme["primary"], alpha)
            grad_surf = pygame.Surface((2, self.ui.height), pygame.SRCALPHA)
            grad_surf.fill(color)
            self.ui.screen.blit(grad_surf, (x, 0))
    
    def draw_enhanced_main_menu(self, mouse_pos: Tuple[int, int]):
        """Draw enhanced main menu with professional styling"""
        if not ENHANCED_UI:
            return self.draw_standard_menu(mouse_pos)
        
        theme = self.ui.get_theme()
        center_x = self.ui.width // 2
        start_y = 150
        
        # Draw main title with glow effect
        title_text = "Professional Chess Dice Game"
        title_surface, title_rect = self.ui.fonts['title'].render(title_text, theme["text_primary"])
        title_x = center_x - title_rect.width // 2
        
        # Draw title glow
        glow_surf = pygame.Surface((title_rect.width + 20, title_rect.height + 20), pygame.SRCALPHA)
        glow_color = (*theme["glow"][:3], 40)
        self.ui.fonts['title'].render_to(glow_surf, (10, 10), title_text, glow_color)
        self.ui.screen.blit(glow_surf, (title_x - 10, start_y - 10))
        
        # Draw main title
        self.ui.screen.blit(title_surface, (title_x, start_y))
        
        # Draw subtitle
        subtitle = "Enhanced Edition with Smooth Animations"
        subtitle_surface, subtitle_rect = self.ui.fonts['body'].render(subtitle, theme["text_secondary"])
        subtitle_x = center_x - subtitle_rect.width // 2
        self.ui.screen.blit(subtitle_surface, (subtitle_x, start_y + 50))
        
        # Draw enhanced menu buttons
        button_width = 300
        button_height = 60
        button_spacing = 20
        buttons_start_y = start_y + 120
        
        buttons = [
            ("🎮 Start New Game", "play", "success"),
            ("👤 Player vs Player", "pvp", "primary"),
            ("🤖 Player vs AI", "ai", "primary"),
            ("⚙️ Settings", "settings", "primary"),
            ("🎨 Themes", "themes", "primary"),
            ("❌ Exit Game", "quit", "error")
        ]
        
        self.menu_buttons = {}
        
        for i, (text, action, style) in enumerate(buttons):
            y = buttons_start_y + i * (button_height + button_spacing)
            x = center_x - button_width // 2
            
            # Check if button is hovered
            button_rect = pygame.Rect(x, y, button_width, button_height)
            hovered = button_rect.collidepoint(mouse_pos)
            
            # Extract icon and text
            if " " in text:
                icon_text, button_text = text.split(" ", 1)
            else:
                icon_text, button_text = "", text
            
            # Draw enhanced button
            drawn_rect = self.ui.draw_enhanced_button(
                x, y, button_width, button_height,
                button_text, style, None, f"menu_{action}", hovered
            )
            
            # Store button for click detection
            self.menu_buttons[action] = drawn_rect
            
            # Add particle effects on hover
            if hovered and pygame.math.random() < 0.1:
                particle_x = x + pygame.math.random() * button_width
                particle_y = y + button_height
                self.ui.create_particle_explosion(particle_x, particle_y, theme["accent"])
    
    def draw_standard_menu(self, mouse_pos: Tuple[int, int]):
        """Fallback menu for standard UI"""
        # Basic menu implementation for compatibility
        pass
    
    def handle_menu_click(self, mouse_pos: Tuple[int, int]):
        """Handle menu button clicks"""
        if not hasattr(self, 'menu_buttons'):
            return
            
        for action, button_rect in self.menu_buttons.items():
            if button_rect.collidepoint(mouse_pos):
                if action == "quit":
                    self.running = False
                elif action == "play" or action == "ai":
                    self.start_game_vs_ai()
                elif action == "pvp":
                    self.start_game_vs_player()
                elif action == "settings":
                    self.show_settings()
                elif action == "themes":
                    self.show_themes()
                break
    
    def start_game_vs_ai(self):
        """Start game against AI with enhanced graphics"""
        print("🎮 Starting Enhanced Game vs AI...")
        self.play_sound('notification')
        
        # Create particle explosion effect
        if ENHANCED_UI:
            center_x, center_y = self.ui.width // 2, self.ui.height // 2
            self.ui.create_particle_explosion(center_x, center_y, (0, 255, 100))
        
        # Initialize game
        game_state = self.engine.start_new_game(GameMode.VS_AI)
        self.run_enhanced_game_loop(game_state)
    
    def start_game_vs_player(self):
        """Start player vs player game"""
        print("👥 Starting Enhanced Game vs Player...")
        self.play_sound('notification')
        
        game_state = self.engine.start_new_game(GameMode.VS_PLAYER)
        self.run_enhanced_game_loop(game_state)
    
    def show_settings(self):
        """Show settings menu"""
        print("⚙️ Opening Settings...")
        self.play_sound('button_click')
    
    def show_themes(self):
        """Show theme selection"""
        print("🎨 Opening Theme Selection...")
        self.play_sound('button_click')
    
    def run_enhanced_game_loop(self, game_state: GameState):
        """Run enhanced game loop with smooth animations"""
        print("🎯 Enhanced Game Loop Started!")
        
        last_time = time.time()
        
        while self.running and not game_state.is_game_over():
            current_time = time.time()
            delta_time = current_time - last_time
            last_time = current_time
            
            # Update performance
            self.update_performance_stats(delta_time)
            
            # Update animations
            if ENHANCED_UI:
                self.ui.update_performance(delta_time)
            
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return  # Return to main menu
                    elif event.key == pygame.K_SPACE:
                        # Roll dice
                        self.engine.roll_dice(game_state)
                        self.play_sound('dice_roll')
            
            # Clear screen
            theme = self.ui.get_theme() if hasattr(self.ui, 'get_theme') else {"background": (18, 18, 24)}
            self.ui.screen.fill(theme["background"])
            
            # Draw game UI (placeholder - would implement full game UI)
            self.draw_game_placeholder()
            
            # Draw FPS counter
            if ENHANCED_UI:
                self.ui.draw_fps_counter()
            
            # Update display
            pygame.display.flip()
            self.clock.tick(self.target_fps)
    
    def draw_game_placeholder(self):
        """Placeholder for game UI"""
        if ENHANCED_UI:
            theme = self.ui.get_theme()
            text = "Enhanced Game Mode - Press SPACE to roll dice, ESC to return"
            text_surface, text_rect = self.ui.fonts['body'].render(text, theme["text_primary"])
            x = (self.ui.width - text_rect.width) // 2
            y = self.ui.height // 2
            self.ui.screen.blit(text_surface, (x, y))

if __name__ == "__main__":
    try:
        game = OptimizedChessGame()
        game.run()
    except Exception as e:
        print(f"❌ Critical error: {e}")
        import traceback
        traceback.print_exc()
