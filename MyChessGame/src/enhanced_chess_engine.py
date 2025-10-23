"""
Enhanced Chess Dice Game Engine
Fixed logic errors and improved gameplay mechanics
"""

import chess
import chess.engine
import random
import time
import threading
from typing import Optional, List, Dict, Any, Tuple
from enum import Enum
from dataclasses import dataclass
import json

class GameMode(Enum):
    SINGLE_PLAYER = "single"
    TWO_PLAYER = "two_player"
    VS_AI = "vs_ai"

class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    THINKING = "thinking"

class GameResult(Enum):
    ONGOING = "ongoing"
    WHITE_WINS = "white_wins"
    BLACK_WINS = "black_wins"
    DRAW = "draw"
    STALEMATE = "stalemate"
    INSUFFICIENT_MATERIAL = "insufficient_material"

@dataclass
class MoveInfo:
    """Enhanced move information"""
    move: chess.Move
    san: str
    piece_type: chess.PieceType
    is_capture: bool
    is_check: bool
    is_checkmate: bool
    is_castling: bool
    is_en_passant: bool
    promotion_piece: Optional[chess.PieceType] = None
    dice_constraint: Optional[chess.PieceType] = None

class EnhancedDiceManager:
    """Professional dice management with proper validation"""
    
    PIECE_NAMES = {
        chess.PAWN: "pawn",
        chess.ROOK: "rook", 
        chess.KNIGHT: "knight",
        chess.BISHOP: "bishop",
        chess.QUEEN: "queen",
        chess.KING: "king"
    }
    
    PIECE_SYMBOLS = {
        chess.PAWN: "♟",
        chess.ROOK: "♜",
        chess.KNIGHT: "♞", 
        chess.BISHOP: "♝",
        chess.QUEEN: "♛",
        chess.KING: "♚"
    }
    
    def __init__(self):
        self.current_roll = None
        self.roll_history = []
        self.consecutive_same_rolls = 0
        self.last_roll_piece = None
        
    def roll_dice(self) -> chess.PieceType:
        """Roll dice with anti-repetition logic"""
        pieces = list(self.PIECE_NAMES.keys())
        
        # Prevent too many consecutive same rolls
        if self.consecutive_same_rolls >= 2:
            pieces = [p for p in pieces if p != self.last_roll_piece]
        
        # Weighted probability (slightly favor pawns and pieces over king)
        weights = {
            chess.PAWN: 2.0,    # More likely
            chess.ROOK: 1.5,
            chess.KNIGHT: 1.5,
            chess.BISHOP: 1.5,
            chess.QUEEN: 1.2,
            chess.KING: 0.8     # Less likely
        }
        
        # Create weighted list
        weighted_pieces = []
        for piece in pieces:
            count = int(weights.get(piece, 1.0) * 10)
            weighted_pieces.extend([piece] * count)
        
        # Roll
        rolled_piece = random.choice(weighted_pieces)
        
        # Update history
        if rolled_piece == self.last_roll_piece:
            self.consecutive_same_rolls += 1
        else:
            self.consecutive_same_rolls = 1
            
        self.last_roll_piece = rolled_piece
        self.current_roll = rolled_piece
        self.roll_history.append((rolled_piece, time.time()))
        
        # Keep only last 20 rolls
        if len(self.roll_history) > 20:
            self.roll_history = self.roll_history[-20:]
            
        return rolled_piece
    
    def get_legal_moves_for_piece(self, board: chess.Board, piece_type: chess.PieceType, 
                                 color: chess.Color) -> List[chess.Move]:
        """Get all legal moves for a specific piece type"""
        legal_moves = []
        
        for move in board.legal_moves:
            piece = board.piece_at(move.from_square)
            if piece and piece.piece_type == piece_type and piece.color == color:
                legal_moves.append(move)
        
        return legal_moves
    
    def has_legal_moves_for_piece(self, board: chess.Board, piece_type: chess.PieceType,
                                 color: chess.Color) -> bool:
        """Check if there are any legal moves for the piece type"""
        return len(self.get_legal_moves_for_piece(board, piece_type, color)) > 0
    
    def get_piece_name(self, piece_type: chess.PieceType) -> str:
        """Get piece name"""
        return self.PIECE_NAMES.get(piece_type, "unknown")
    
    def get_piece_symbol(self, piece_type: chess.PieceType) -> str:
        """Get piece Unicode symbol"""
        return self.PIECE_SYMBOLS.get(piece_type, "?")

class EnhancedAIPlayer:
    """Enhanced AI player with better strategy"""
    
    def __init__(self, difficulty: str = "medium"):
        self.difficulty = difficulty
        self.engine = None
        self.search_depth = self.get_search_depth()
        self.thinking_time = self.get_thinking_time()
        
    def get_search_depth(self) -> int:
        """Get search depth based on difficulty"""
        depths = {
            "easy": 2,
            "medium": 4,
            "hard": 6,
            "expert": 8
        }
        return depths.get(self.difficulty, 4)
    
    def get_thinking_time(self) -> float:
        """Get thinking time based on difficulty"""
        times = {
            "easy": 0.5,
            "medium": 1.0,
            "hard": 2.0,
            "expert": 3.0
        }
        return times.get(self.difficulty, 1.0)
    
    def evaluate_position(self, board: chess.Board) -> float:
        """Simple position evaluation"""
        if board.is_checkmate():
            return -1000 if board.turn == chess.WHITE else 1000
        if board.is_stalemate() or board.is_insufficient_material():
            return 0
            
        # Material values
        piece_values = {
            chess.PAWN: 1,
            chess.KNIGHT: 3,
            chess.BISHOP: 3,
            chess.ROOK: 5,
            chess.QUEEN: 9,
            chess.KING: 0
        }
        
        score = 0
        for square in chess.SQUARES:
            piece = board.piece_at(square)
            if piece:
                value = piece_values.get(piece.piece_type, 0)
                if piece.color == chess.WHITE:
                    score += value
                else:
                    score -= value
        
        # Positional bonuses
        if board.is_check():
            score += 0.5 if board.turn == chess.BLACK else -0.5
            
        # Mobility bonus
        legal_moves = len(list(board.legal_moves))
        if board.turn == chess.WHITE:
            score += legal_moves * 0.1
        else:
            score -= legal_moves * 0.1
            
        return score
    
    def minimax(self, board: chess.Board, depth: int, alpha: float, beta: float,
               maximizing: bool, dice_constraint: Optional[chess.PieceType]) -> Tuple[float, Optional[chess.Move]]:
        """Minimax with alpha-beta pruning and dice constraints"""
        if depth == 0 or board.is_game_over():
            return self.evaluate_position(board), None
        
        # Get legal moves considering dice constraint
        if dice_constraint:
            legal_moves = []
            for move in board.legal_moves:
                piece = board.piece_at(move.from_square)
                if piece and piece.piece_type == dice_constraint:
                    legal_moves.append(move)
        else:
            legal_moves = list(board.legal_moves)
        
        if not legal_moves:
            return self.evaluate_position(board), None
        
        best_move = None
        
        if maximizing:
            max_eval = float('-inf')
            for move in legal_moves:
                board.push(move)
                eval_score, _ = self.minimax(board, depth - 1, alpha, beta, False, None)
                board.pop()
                
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = move
                
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
                    
            return max_eval, best_move
        else:
            min_eval = float('inf')
            for move in legal_moves:
                board.push(move)
                eval_score, _ = self.minimax(board, depth - 1, alpha, beta, True, None)
                board.pop()
                
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = move
                
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
                    
            return min_eval, best_move
    
    def get_best_move(self, board: chess.Board, 
                     dice_constraint: Optional[chess.PieceType] = None) -> Optional[chess.Move]:
        """Get the best move considering dice constraints"""
        if dice_constraint:
            legal_moves = []
            for move in board.legal_moves:
                piece = board.piece_at(move.from_square)
                if piece and piece.piece_type == dice_constraint:
                    legal_moves.append(move)
        else:
            legal_moves = list(board.legal_moves)
        
        if not legal_moves:
            return None
        
        # For easy difficulty, add some randomness
        if self.difficulty == "easy" and random.random() < 0.3:
            return random.choice(legal_moves)
        
        # Use minimax for better moves
        _, best_move = self.minimax(board, self.search_depth, float('-inf'), float('inf'), 
                                   board.turn == chess.WHITE, dice_constraint)
        
        return best_move or random.choice(legal_moves)

class EnhancedChessEngine:
    """Enhanced chess game engine with perfect logic"""
    
    def __init__(self):
        self.board = chess.Board()
        self.game_mode = GameMode.SINGLE_PLAYER
        self.game_state = GameState.MENU
        self.dice_manager = EnhancedDiceManager()
        self.ai_player = EnhancedAIPlayer()
        
        # Game timing
        self.game_start_time = None
        self.move_start_time = None
        self.total_game_time = 0
        self.move_times = []
        
        # Move history with enhanced info
        self.move_history: List[MoveInfo] = []
        self.position_history = []
        
        # Current state
        self.current_dice_roll = None
        self.dice_rolled_this_turn = False
        self.selected_square = None
        self.legal_moves = []
        
        # Statistics
        self.stats = {
            'games_played': 0,
            'games_won': 0,
            'games_lost': 0,
            'games_drawn': 0,
            'total_moves': 0,
            'average_move_time': 0,
            'dice_roll_stats': {}
        }
        
        # Game result
        self.game_result = GameResult.ONGOING
        
    def start_new_game(self, mode: GameMode = GameMode.SINGLE_PLAYER, 
                      ai_difficulty: str = "medium"):
        """Start a new game with proper initialization"""
        self.board = chess.Board()
        self.game_mode = mode
        self.game_state = GameState.PLAYING
        self.ai_player = EnhancedAIPlayer(ai_difficulty)
        
        # Reset game state
        self.current_dice_roll = None
        self.dice_rolled_this_turn = False
        self.selected_square = None
        self.legal_moves = []
        self.move_history = []
        self.position_history = [self.board.copy()]
        self.game_result = GameResult.ONGOING
        
        # Reset timing
        self.game_start_time = time.time()
        self.move_start_time = time.time()
        self.total_game_time = 0
        self.move_times = []
        
        # Reset dice manager
        self.dice_manager = EnhancedDiceManager()
        
        print(f"New game started: {mode.value} mode")
        
    def roll_dice(self) -> Optional[chess.PieceType]:
        """Roll dice for current turn"""
        if self.dice_rolled_this_turn:
            return self.current_dice_roll
            
        if self.game_state != GameState.PLAYING:
            return None
            
        # Roll the dice
        rolled_piece = self.dice_manager.roll_dice()
        self.current_dice_roll = rolled_piece
        self.dice_rolled_this_turn = True
        
        # Update stats
        piece_name = self.dice_manager.get_piece_name(rolled_piece)
        if piece_name not in self.stats['dice_roll_stats']:
            self.stats['dice_roll_stats'][piece_name] = 0
        self.stats['dice_roll_stats'][piece_name] += 1
        
        # Check if player has any legal moves with this piece
        if not self.dice_manager.has_legal_moves_for_piece(self.board, rolled_piece, self.board.turn):
            print(f"No legal moves for {piece_name}. Turn passes to opponent.")
            self.end_turn()
            return rolled_piece
            
        # Get legal moves for this piece type
        self.legal_moves = self.dice_manager.get_legal_moves_for_piece(
            self.board, rolled_piece, self.board.turn)
        
        print(f"Rolled {piece_name}. {len(self.legal_moves)} legal moves available.")
        return rolled_piece
    
    def select_square(self, square: int) -> bool:
        """Select a square on the board"""
        if self.game_state != GameState.PLAYING:
            return False
            
        # If no dice rolled yet, can't select
        if not self.dice_rolled_this_turn:
            return False
            
        piece = self.board.piece_at(square)
        
        # If selecting own piece of correct type
        if (piece and piece.color == self.board.turn and 
            piece.piece_type == self.current_dice_roll):
            self.selected_square = square
            return True
            
        # If trying to move to this square
        if self.selected_square is not None:
            move = chess.Move(self.selected_square, square)
            
            # Check for promotion
            piece = self.board.piece_at(self.selected_square)
            if (piece and piece.piece_type == chess.PAWN and 
                ((piece.color == chess.WHITE and chess.square_rank(square) == 7) or
                 (piece.color == chess.BLACK and chess.square_rank(square) == 0))):
                # Default to queen promotion
                move = chess.Move(self.selected_square, square, chess.QUEEN)
            
            return self.make_move(move)
            
        return False
    
    def make_move(self, move: chess.Move) -> bool:
        """Make a move with validation"""
        if self.game_state != GameState.PLAYING:
            return False
            
        # Validate move is legal
        if move not in self.board.legal_moves:
            return False
            
        # Validate piece type matches dice roll
        piece = self.board.piece_at(move.from_square)
        if not piece or piece.piece_type != self.current_dice_roll:
            return False
            
        # Calculate move time
        if self.move_start_time:
            move_time = time.time() - self.move_start_time
            self.move_times.append(move_time)
        
        # Create move info
        move_info = MoveInfo(
            move=move,
            san=self.board.san(move),
            piece_type=piece.piece_type,
            is_capture=self.board.is_capture(move),
            is_check=self.board.gives_check(move),
            is_checkmate=False,  # Will be updated after move
            is_castling=self.board.is_castling(move),
            is_en_passant=self.board.is_en_passant(move),
            promotion_piece=move.promotion,
            dice_constraint=self.current_dice_roll
        )
        
        # Make the move
        self.board.push(move)
        self.position_history.append(self.board.copy())
        
        # Update move info with post-move state
        move_info.is_checkmate = self.board.is_checkmate()
        self.move_history.append(move_info)
        
        # Update statistics
        self.stats['total_moves'] += 1
        if self.move_times:
            self.stats['average_move_time'] = sum(self.move_times) / len(self.move_times)
        
        # Check game end conditions
        self.check_game_end()
        
        # End turn
        self.end_turn()
        
        print(f"Move: {move_info.san}")
        
        return True
    
    def end_turn(self):
        """End the current turn"""
        self.dice_rolled_this_turn = False
        self.current_dice_roll = None
        self.selected_square = None
        self.legal_moves = []
        self.move_start_time = time.time()
        
        # Handle AI turn
        if (self.game_mode == GameMode.VS_AI and 
            self.board.turn == chess.BLACK and 
            self.game_state == GameState.PLAYING):
            self.handle_ai_turn()
    
    def handle_ai_turn(self):
        """Handle AI player's turn"""
        self.game_state = GameState.THINKING
        
        def ai_move():
            time.sleep(self.ai_player.thinking_time)  # Simulate thinking
            
            if self.game_state != GameState.THINKING:
                return
                
            # AI rolls dice
            ai_dice_roll = self.dice_manager.roll_dice()
            self.current_dice_roll = ai_dice_roll
            self.dice_rolled_this_turn = True
            
            # Get AI move
            ai_move = self.ai_player.get_best_move(self.board, ai_dice_roll)
            
            if ai_move and self.game_state == GameState.THINKING:
                self.game_state = GameState.PLAYING
                self.make_move(ai_move)
            else:
                # No legal moves, pass turn
                self.game_state = GameState.PLAYING
                self.end_turn()
        
        # Run AI in separate thread to avoid blocking
        ai_thread = threading.Thread(target=ai_move)
        ai_thread.daemon = True
        ai_thread.start()
    
    def check_game_end(self):
        """Check if the game has ended"""
        if self.board.is_checkmate():
            if self.board.turn == chess.WHITE:
                self.game_result = GameResult.BLACK_WINS
                self.stats['games_lost'] += 1
            else:
                self.game_result = GameResult.WHITE_WINS
                self.stats['games_won'] += 1
            self.game_state = GameState.GAME_OVER
            
        elif self.board.is_stalemate():
            self.game_result = GameResult.STALEMATE
            self.stats['games_drawn'] += 1
            self.game_state = GameState.GAME_OVER
            
        elif self.board.is_insufficient_material():
            self.game_result = GameResult.INSUFFICIENT_MATERIAL
            self.stats['games_drawn'] += 1
            self.game_state = GameState.GAME_OVER
            
        elif self.board.is_seventyfive_moves() or self.board.is_fivefold_repetition():
            self.game_result = GameResult.DRAW
            self.stats['games_drawn'] += 1
            self.game_state = GameState.GAME_OVER
            
        if self.game_state == GameState.GAME_OVER:
            self.stats['games_played'] += 1
            self.total_game_time = time.time() - self.game_start_time if self.game_start_time else 0
            print(f"Game ended: {self.game_result.value}")
    
    def get_game_state_dict(self) -> Dict[str, Any]:
        """Get current game state as dictionary"""
        return {
            'board': self.board,
            'game_mode': self.game_mode,
            'game_state': self.game_state,
            'current_player': self.board.turn,
            'current_dice_roll': self.current_dice_roll,
            'dice_rolled': self.dice_rolled_this_turn,
            'selected_square': self.selected_square,
            'legal_moves': self.legal_moves,
            'move_history': self.move_history,
            'game_result': self.game_result,
            'in_check': self.board.is_check(),
            'game_time': int(self.total_game_time) if self.game_start_time else 0,
            'move_stack': list(self.board.move_stack),
            'stats': self.stats,
            'current_allowed_piece': self.dice_manager.get_piece_name(self.current_dice_roll) if self.current_dice_roll else None
        }
    
    def undo_move(self) -> bool:
        """Undo the last move"""
        if len(self.move_history) == 0:
            return False
            
        if self.game_state not in [GameState.PLAYING, GameState.GAME_OVER]:
            return False
            
        # Pop move from board
        if self.board.move_stack:
            self.board.pop()
            
        # Remove from history
        if self.move_history:
            self.move_history.pop()
            
        if self.position_history:
            self.position_history.pop()
            
        # Reset turn state
        self.dice_rolled_this_turn = False
        self.current_dice_roll = None
        self.selected_square = None
        self.legal_moves = []
        self.game_result = GameResult.ONGOING
        self.game_state = GameState.PLAYING
        
        return True
    
    def get_legal_moves_for_square(self, square: int) -> List[chess.Move]:
        """Get legal moves from a specific square"""
        moves = []
        piece = self.board.piece_at(square)
        
        if (piece and piece.color == self.board.turn and 
            (not self.current_dice_roll or piece.piece_type == self.current_dice_roll)):
            
            for move in self.board.legal_moves:
                if move.from_square == square:
                    moves.append(move)
                    
        return moves
    
    def save_game(self, filename: str) -> bool:
        """Save game to PGN format"""
        try:
            import chess.pgn
            
            game = chess.pgn.Game()
            game.headers["Event"] = "Chess Dice Game"
            game.headers["Date"] = time.strftime("%Y.%m.%d")
            game.headers["White"] = "Player"
            game.headers["Black"] = "AI" if self.game_mode == GameMode.VS_AI else "Player"
            
            # Add moves
            node = game
            for move_info in self.move_history:
                node = node.add_variation(move_info.move)
                node.comment = f"Dice: {self.dice_manager.get_piece_name(move_info.dice_constraint)}"
            
            # Save to file
            with open(filename, 'w') as f:
                print(game, file=f)
                
            return True
        except Exception as e:
            print(f"Error saving game: {e}")
            return False
    
    def load_game(self, filename: str) -> bool:
        """Load game from PGN format"""
        try:
            import chess.pgn
            
            with open(filename, 'r') as f:
                game = chess.pgn.read_game(f)
                
            if not game:
                return False
                
            # Reset to start
            self.board = chess.Board()
            self.move_history = []
            self.position_history = [self.board.copy()]
            
            # Replay moves
            node = game
            while node.variations:
                node = node.variations[0]
                move = node.move
                
                # Make move
                piece = self.board.piece_at(move.from_square)
                if piece:
                    move_info = MoveInfo(
                        move=move,
                        san=self.board.san(move),
                        piece_type=piece.piece_type,
                        is_capture=self.board.is_capture(move),
                        is_check=self.board.gives_check(move),
                        is_checkmate=False,
                        is_castling=self.board.is_castling(move),
                        is_en_passant=self.board.is_en_passant(move),
                        dice_constraint=piece.piece_type
                    )
                    
                    self.board.push(move)
                    self.position_history.append(self.board.copy())
                    self.move_history.append(move_info)
            
            self.game_state = GameState.PLAYING
            self.check_game_end()
            
            return True
        except Exception as e:
            print(f"Error loading game: {e}")
            return False
