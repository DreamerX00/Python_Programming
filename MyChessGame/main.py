"""
Chess Dice Game - Main Entry Point
Professional chess game with enhanced UI and flawless logic

Author: AI Assistant
Version: 2.0 Professional Edition
"""

import pygame
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main entry point for the Professional Chess Dice Game"""
    
    print("=" * 60)
    print("CHESS DICE GAME - Professional Edition")
    print("=" * 60)
    print("Revolutionary chess game with professional UI and perfect logic")
    print("Features: Beautiful themes, flawless AI, smooth animations")
    print("=" * 60)
    
    try:
        # Import the professional game class
        from professional_chess_game import ProfessionalChessGame
        
        # Create and run the professional game
        print("Initializing Professional Chess Dice Game...")
        game = ProfessionalChessGame()
        
        print("Starting professional game...")
        game.run()
        
    except ImportError as e:
        print(f"Error importing game modules: {e}")
        print("Make sure all dependencies are installed:")
        print("pip install -r requirements.txt")
        
        # Fallback to old system if professional fails
        print("\\nFalling back to legacy system...")
        try:
            from src.chess_dice_game import ChessDiceGame
            game = ChessDiceGame()
            game.run()
        except Exception as fallback_error:
            print(f"Fallback also failed: {fallback_error}")
            return 1
        
    except Exception as e:
        print(f"An error occurred while running the game: {e}")
        print("Check the console for more details.")
        return 1
    
    print("Chess Dice Game closed successfully.")
    return 0

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_modules = [
        'pygame',
        'chess', 
        'psycopg2',
        'sqlalchemy',
        'bcrypt',
        'PIL'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            missing_modules.append(module)
    
    if missing_modules:
        print("Missing required dependencies:")
        for module in missing_modules:
            print(f"  - {module}")
        print("\\nPlease install missing dependencies with:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def show_game_info():
    """Display game information and controls"""
    print("\\nGAME FEATURES:")
    print("• Dice-based movement mechanics")
    print("• User authentication system") 
    print("• PostgreSQL database integration")
    print("• AI opponents with 4 difficulty levels")
    print("• Visual effects and animations")
    print("• Sound effects and background music")
    print("• Statistics tracking and leaderboards")
    print("• Save/load game functionality")
    
    print("\\nGAME RULES:")
    print("1. Roll dice at the beginning of each turn")
    print("2. Move only pieces of the type shown on the dice")
    print("3. All traditional chess rules apply")
    print("4. If no legal moves available for rolled piece, turn passes")
    print("5. Win by checkmate, lose by being checkmated, draw by stalemate")
    
    print("\\nCONTROLS:")
    print("• Mouse: Click to select pieces and make moves")
    print("• R: Roll dice")
    print("• N: New game")
    print("• H: Toggle help")
    print("• ESC: Main menu")
    print("• Space: Pause game")

def setup_database():
    """Setup database if needed"""
    print("\\nDatabase Setup:")
    print("To use the full database features, set up PostgreSQL:")
    print("1. Install PostgreSQL")
    print("2. Create database 'chess_dice_game'")
    print("3. Run the schema from database/schema.sql")
    print("4. Update connection string in src/database_manager.py")
    print("\\nThe game will work in offline mode without database setup.")

if __name__ == "__main__":
    print("Chess Dice Game Launcher")
    
    # Show game information
    show_game_info()
    
    # Check dependencies
    print("\\nChecking dependencies...")
    if not check_dependencies():
        sys.exit(1)
    
    print("All dependencies found!")
    
    # Show database setup info
    setup_database()
    
    # Ask user if they want to continue
    print("\\n" + "=" * 60)
    response = input("Press Enter to start the game (or 'q' to quit): ").strip().lower()
    
    if response == 'q':
        print("Goodbye!")
        sys.exit(0)
    
    # Run the game
    exit_code = main()
    sys.exit(exit_code)
