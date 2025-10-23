"""
Professional Chess Game Launcher - Test Version
Simple launcher to test the professional components
"""

import os
import sys
import traceback

def test_imports():
    """Test if we can import all components"""
    try:
        print("Testing professional components...")
        
        # Test basic imports
        import pygame
        print("✅ Pygame imported")
        
        import chess
        print("✅ Python-chess imported")
        
        # Test our components
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        
        try:
            from src.enhanced_chess_engine import EnhancedChessEngine, GameMode
            print("✅ Enhanced chess engine imported")
            
            engine = EnhancedChessEngine()
            print("✅ Chess engine created")
            
        except Exception as e:
            print(f"❌ Chess engine error: {e}")
            traceback.print_exc()
            return False
            
        try:
            from src.professional_chess_ui import ProfessionalChessUI, UIState
            print("✅ Professional UI imported")
            
            # Don't create UI yet, just test import
            
        except Exception as e:
            print(f"❌ Professional UI error: {e}")
            traceback.print_exc()
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Import error: {e}")
        traceback.print_exc()
        return False

def test_engine():
    """Test the chess engine"""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from src.enhanced_chess_engine import EnhancedChessEngine, GameMode
        
        engine = EnhancedChessEngine()
        print("Testing chess engine...")
        
        # Test starting a game
        engine.start_new_game(GameMode.SINGLE_PLAYER)
        print("✅ Game started")
        
        # Test dice rolling
        piece = engine.roll_dice()
        print(f"✅ Dice rolled: {piece}")
        
        # Test game state
        state = engine.get_game_state_dict()
        print(f"✅ Game state retrieved: {len(state)} fields")
        
        return True
        
    except Exception as e:
        print(f"❌ Engine test failed: {e}")
        traceback.print_exc()
        return False

def run_simple_test():
    """Run a simple test of the professional game"""
    try:
        import pygame
        
        pygame.init()
        pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Professional Chess - Test")
        
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        
        from src.enhanced_chess_engine import EnhancedChessEngine, GameMode
        
        engine = EnhancedChessEngine()
        engine.start_new_game(GameMode.SINGLE_PLAYER)
        
        print("✅ Simple test successful!")
        print("Press any key to continue...")
        
        # Simple event loop
        clock = pygame.time.Clock()
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    running = False
            
            # Fill screen with a color to show it's working
            screen = pygame.display.get_surface()
            screen.fill((50, 50, 50))
            
            # Draw a simple message
            font = pygame.font.Font(None, 48)
            text = font.render("Professional Chess - Test OK", True, (255, 255, 255))
            screen.blit(text, (100, 250))
            
            pygame.display.flip()
            clock.tick(60)
        
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ Simple test failed: {e}")
        traceback.print_exc()
        return False

def main():
    print("🎮 Professional Chess Game - Component Test")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("❌ Import test failed")
        return 1
    
    print("\\n" + "=" * 50)
    
    # Test engine
    if not test_engine():
        print("❌ Engine test failed")
        return 1
    
    print("\\n" + "=" * 50)
    
    # Run simple test
    if not run_simple_test():
        print("❌ Simple test failed")
        return 1
    
    print("\\n✅ All tests passed!")
    print("\\nTo run the full professional game:")
    print("python professional_chess_game.py")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
