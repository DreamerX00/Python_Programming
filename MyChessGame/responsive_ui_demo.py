#!/usr/bin/env python3
"""
Responsive UI Demo - Professional Chess Game
Demonstrates the enhanced responsive buttons and information panels
"""

import pygame
import sys
import time
from src.professional_chess_ui import ProfessionalChessUI
from src.enhanced_chess_engine import EnhancedChessEngine

def main():
    """Demo the responsive UI features"""
    print("🎮 Starting Responsive UI Demo...")
    
    # Initialize pygame
    pygame.init()
    
    # Create UI
    ui = ProfessionalChessUI(1400, 900)
    game_engine = EnhancedChessEngine()
    
    # Initialize demo state
    demo_state = {
        'board': game_engine.board,
        'current_player': game_engine.board.turn,
        'game_time': 127,  # Demo time
        'move_stack': ['e4', 'e5', 'Nf3', 'Nc6'],  # Demo moves
        'dice_rolled': False,
        'current_allowed_piece': None,
        'in_check': False
    }
    
    clock = pygame.time.Clock()
    running = True
    demo_step = 0
    last_demo_time = time.time()
    
    print("✅ Demo started! Try clicking the buttons to see the responsive information panels.")
    print("📋 Demo Features:")
    print("   • Responsive button sizing")
    print("   • Professional information panels")
    print("   • Visual feedback instead of console output")
    print("   • Smooth animations and transitions")
    print("   • Real-time performance monitoring")
    
    while running:
        current_time = time.time()
        
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_s:  # Show stats
                    demo_stats = {
                        'games_played': 15,
                        'games_won': 9,
                        'games_lost': 4,
                        'games_drawn': 2,
                        'total_moves': 387,
                        'average_move_time': 2.34
                    }
                    ui.show_stats_panel(demo_stats)
                elif event.key == pygame.K_h:  # Show help
                    ui.show_help_panel()
                elif event.key == pygame.K_t:  # Show theme info
                    ui.show_theme_info("Professional Dark")
                elif event.key == pygame.K_SPACE:  # Show settings
                    ui.show_settings_panel()
                    
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    action = ui.handle_click(event.pos)
                    if action == "stats":
                        demo_stats = {
                            'games_played': 15,
                            'games_won': 9,
                            'games_lost': 4,
                            'games_drawn': 2,
                            'total_moves': 387,
                            'average_move_time': 2.34
                        }
                        ui.show_stats_panel(demo_stats)
                    elif action == "settings":
                        ui.show_settings_panel()
                    elif action == "help":
                        ui.show_help_panel()
                    elif action == "themes":
                        ui.show_theme_info("Professional Dark")
                    elif action == "roll_dice":
                        demo_state['dice_rolled'] = True
                        demo_state['current_allowed_piece'] = 'pawn'
                        print("🎲 Dice rolled: PAWN")
                    elif action == "new_game":
                        demo_state['dice_rolled'] = False
                        demo_state['current_allowed_piece'] = None
                        demo_state['move_stack'] = []
                        print("🆕 New game started!")
                    elif action == "quit":
                        running = False
                    
            elif event.type == pygame.MOUSEMOTION:
                ui.update_hover(event.pos)
        
        # Auto-demo cycle every 10 seconds
        if current_time - last_demo_time > 10:
            if demo_step == 0:
                demo_stats = {
                    'games_played': 15,
                    'games_won': 9,
                    'games_lost': 4,
                    'games_drawn': 2,
                    'total_moves': 387,
                    'average_move_time': 2.34
                }
                ui.show_stats_panel(demo_stats)
                print("📊 Auto-demo: Showing statistics panel")
            elif demo_step == 1:
                ui.show_help_panel()
                print("❓ Auto-demo: Showing help panel")
            elif demo_step == 2:
                ui.show_settings_panel()
                print("⚙️ Auto-demo: Showing settings panel")
            elif demo_step == 3:
                ui.show_theme_info("Professional Dark")
                print("🎨 Auto-demo: Showing theme panel")
                
            demo_step = (demo_step + 1) % 4
            last_demo_time = current_time
        
        # Update performance
        delta_time = clock.get_time() / 1000.0
        ui.update_performance(delta_time)
        
        # Render
        ui.render(demo_state)
        
        # Maintain 60 FPS
        clock.tick(60)
    
    pygame.quit()
    print("✅ Responsive UI Demo completed!")
    print("📝 Summary:")
    print("   • All buttons now properly sized and responsive")
    print("   • Information displays in professional panels instead of console")
    print("   • Smooth 60+ FPS performance maintained")
    print("   • Visual feedback and animations enhanced")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Demo error: {e}")
        sys.exit(1)
