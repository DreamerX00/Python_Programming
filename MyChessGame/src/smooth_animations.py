"""
Smooth Animation System for Professional Chess Game
Provides smooth transitions, easing functions, and performance optimizations
"""

import pygame
import math
import time
from typing import Dict, List, Tuple, Optional, Callable, Any
from dataclasses import dataclass
from enum import Enum

class EaseType(Enum):
    """Animation easing types"""
    LINEAR = "linear"
    EASE_IN = "ease_in"
    EASE_OUT = "ease_out"
    EASE_IN_OUT = "ease_in_out"
    BOUNCE = "bounce"
    ELASTIC = "elastic"

@dataclass
class Animation:
    """Animation data structure"""
    target_object: Any
    property_name: str
    start_value: float
    end_value: float
    duration: float
    ease_type: EaseType
    start_time: float
    on_complete: Optional[Callable] = None
    
class AnimationManager:
    """Manages smooth animations and transitions"""
    
    def __init__(self):
        self.animations: Dict[str, Animation] = {}
        self.particles: List[Dict] = []
        self.time_scale = 1.0
        
    def animate(self, animation_id: str, target_object: Any, property_name: str,
                start_value: float, end_value: float, duration: float,
                ease_type: EaseType = EaseType.EASE_OUT, on_complete: Callable = None):
        """Start a new animation"""
        animation = Animation(
            target_object=target_object,
            property_name=property_name,
            start_value=start_value,
            end_value=end_value,
            duration=duration,
            ease_type=ease_type,
            start_time=time.time(),
            on_complete=on_complete
        )
        
        self.animations[animation_id] = animation
        
    def ease_function(self, t: float, ease_type: EaseType) -> float:
        """Apply easing function to time value"""
        t = max(0, min(1, t))  # Clamp between 0 and 1
        
        if ease_type == EaseType.LINEAR:
            return t
        elif ease_type == EaseType.EASE_IN:
            return t * t
        elif ease_type == EaseType.EASE_OUT:
            return 1 - (1 - t) * (1 - t)
        elif ease_type == EaseType.EASE_IN_OUT:
            if t < 0.5:
                return 2 * t * t
            else:
                return 1 - pow(-2 * t + 2, 2) / 2
        elif ease_type == EaseType.BOUNCE:
            if t < 1/2.75:
                return 7.5625 * t * t
            elif t < 2/2.75:
                t -= 1.5/2.75
                return 7.5625 * t * t + 0.75
            elif t < 2.5/2.75:
                t -= 2.25/2.75
                return 7.5625 * t * t + 0.9375
            else:
                t -= 2.625/2.75
                return 7.5625 * t * t + 0.984375
        elif ease_type == EaseType.ELASTIC:
            if t == 0 or t == 1:
                return t
            return -(2**(-10 * t)) * math.sin((t - 0.1) * (2 * math.pi) / 0.4)
        
        return t
    
    def update(self, dt: float):
        """Update all animations"""
        current_time = time.time()
        completed_animations = []
        
        for animation_id, animation in self.animations.items():
            # Calculate progress
            elapsed = (current_time - animation.start_time) * self.time_scale
            progress = elapsed / animation.duration
            
            if progress >= 1.0:
                # Animation complete
                progress = 1.0
                completed_animations.append(animation_id)
            
            # Apply easing
            eased_progress = self.ease_function(progress, animation.ease_type)
            
            # Calculate current value
            current_value = animation.start_value + (animation.end_value - animation.start_value) * eased_progress
            
            # Apply to target object
            if hasattr(animation.target_object, animation.property_name):
                setattr(animation.target_object, animation.property_name, current_value)
            elif isinstance(animation.target_object, dict):
                animation.target_object[animation.property_name] = current_value
        
        # Remove completed animations
        for animation_id in completed_animations:
            animation = self.animations.pop(animation_id)
            if animation.on_complete:
                animation.on_complete()
    
    def stop_animation(self, animation_id: str):
        """Stop a specific animation"""
        if animation_id in self.animations:
            del self.animations[animation_id]
    
    def clear_all(self):
        """Clear all animations"""
        self.animations.clear()
        self.particles.clear()
    
    def add_particle(self, x: float, y: float, velocity_x: float, velocity_y: float,
                    color: Tuple[int, int, int], size: float, life: float):
        """Add a particle effect"""
        particle = {
            'x': x,
            'y': y,
            'vx': velocity_x,
            'vy': velocity_y,
            'color': color,
            'size': size,
            'life': life,
            'max_life': life,
            'creation_time': time.time()
        }
        self.particles.append(particle)
    
    def update_particles(self, dt: float):
        """Update particle effects"""
        current_time = time.time()
        
        for particle in self.particles[:]:  # Copy list to modify during iteration
            # Update position
            particle['x'] += particle['vx'] * dt
            particle['y'] += particle['vy'] * dt
            
            # Update life
            elapsed = current_time - particle['creation_time']
            particle['life'] = particle['max_life'] - elapsed
            
            # Apply gravity
            particle['vy'] += 200 * dt  # Gravity effect
            
            # Remove dead particles
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def draw_particles(self, surface: pygame.Surface):
        """Draw all particles"""
        for particle in self.particles:
            if particle['life'] > 0:
                # Calculate alpha based on remaining life
                alpha = int(255 * (particle['life'] / particle['max_life']))
                color = (*particle['color'], alpha)
                
                # Create surface with alpha
                particle_surf = pygame.Surface((particle['size'] * 2, particle['size'] * 2), pygame.SRCALPHA)
                pygame.draw.circle(particle_surf, color, 
                                 (particle['size'], particle['size']), 
                                 particle['size'])
                
                surface.blit(particle_surf, (particle['x'] - particle['size'], 
                                           particle['y'] - particle['size']))

class SmoothValue:
    """A smoothly interpolated value"""
    
    def __init__(self, initial_value: float, smoothing: float = 0.1):
        self.target = initial_value
        self.current = initial_value
        self.smoothing = smoothing
    
    def set_target(self, new_target: float):
        """Set new target value"""
        self.target = new_target
    
    def update(self, dt: float):
        """Update current value towards target"""
        diff = self.target - self.current
        self.current += diff * self.smoothing * dt * 60  # 60 FPS normalization
    
    def get(self) -> float:
        """Get current value"""
        return self.current

class PerformanceOptimizer:
    """Optimizes rendering performance"""
    
    def __init__(self):
        self.fps_history: List[float] = []
        self.target_fps = 60
        self.max_history = 60
        self.dirty_rects: List[pygame.Rect] = []
        
    def add_fps_sample(self, fps: float):
        """Add FPS sample for monitoring"""
        self.fps_history.append(fps)
        if len(self.fps_history) > self.max_history:
            self.fps_history.pop(0)
    
    def get_average_fps(self) -> float:
        """Get average FPS"""
        if not self.fps_history:
            return 0
        return sum(self.fps_history) / len(self.fps_history)
    
    def should_skip_frame(self) -> bool:
        """Determine if frame should be skipped for performance"""
        avg_fps = self.get_average_fps()
        return avg_fps < self.target_fps * 0.8  # Skip if below 80% of target
    
    def add_dirty_rect(self, rect: pygame.Rect):
        """Add dirty rectangle for optimized rendering"""
        self.dirty_rects.append(rect)
    
    def get_dirty_rects(self) -> List[pygame.Rect]:
        """Get and clear dirty rectangles"""
        rects = self.dirty_rects[:]
        self.dirty_rects.clear()
        return rects

class SmoothUI:
    """Smooth UI component with animations"""
    
    def __init__(self):
        self.animation_manager = AnimationManager()
        self.performance_optimizer = PerformanceOptimizer()
        
        # Smooth values for common UI elements
        self.button_hover_scale = SmoothValue(1.0, 0.2)
        self.sidebar_offset = SmoothValue(0.0, 0.15)
        self.board_rotation = SmoothValue(0.0, 0.1)
        
        # Cached surfaces for performance
        self.surface_cache: Dict[str, pygame.Surface] = {}
        self.last_cache_clear = time.time()
        
    def animate_button_hover(self, button_id: str, hovered: bool):
        """Animate button hover effect"""
        target_scale = 1.05 if hovered else 1.0
        self.animation_manager.animate(
            f"button_hover_{button_id}",
            self.button_hover_scale,
            "target",
            self.button_hover_scale.target,
            target_scale,
            0.2,
            EaseType.EASE_OUT
        )
    
    def animate_piece_move(self, piece_id: str, start_pos: Tuple[int, int], 
                          end_pos: Tuple[int, int], duration: float = 0.3):
        """Animate piece movement"""
        piece_data = {'x': start_pos[0], 'y': start_pos[1]}
        
        # Animate X position
        self.animation_manager.animate(
            f"piece_x_{piece_id}",
            piece_data,
            'x',
            start_pos[0],
            end_pos[0],
            duration,
            EaseType.EASE_OUT
        )
        
        # Animate Y position
        self.animation_manager.animate(
            f"piece_y_{piece_id}",
            piece_data,
            'y',
            start_pos[1],
            end_pos[1],
            duration,
            EaseType.EASE_OUT
        )
        
        return piece_data
    
    def create_move_particles(self, x: int, y: int, color: Tuple[int, int, int]):
        """Create particle effect for piece captures"""
        for _ in range(10):
            velocity_x = (pygame.math.random() - 0.5) * 200
            velocity_y = (pygame.math.random() - 0.5) * 200 - 100
            size = pygame.math.random() * 3 + 2
            life = pygame.math.random() * 0.5 + 0.5
            
            self.animation_manager.add_particle(
                x, y, velocity_x, velocity_y, color, size, life
            )
    
    def get_cached_surface(self, cache_key: str, size: Tuple[int, int], 
                          create_func: Callable) -> pygame.Surface:
        """Get cached surface or create new one"""
        # Clear cache every 30 seconds to prevent memory issues
        if time.time() - self.last_cache_clear > 30:
            self.surface_cache.clear()
            self.last_cache_clear = time.time()
        
        if cache_key not in self.surface_cache:
            self.surface_cache[cache_key] = create_func(size)
        
        return self.surface_cache[cache_key]
    
    def update(self, dt: float, fps: float):
        """Update all smooth UI components"""
        self.animation_manager.update(dt)
        self.animation_manager.update_particles(dt)
        
        self.button_hover_scale.update(dt)
        self.sidebar_offset.update(dt)
        self.board_rotation.update(dt)
        
        self.performance_optimizer.add_fps_sample(fps)
    
    def draw_smooth_rect(self, surface: pygame.Surface, color: Tuple[int, int, int],
                        rect: pygame.Rect, border_radius: int = 0, alpha: int = 255):
        """Draw rectangle with smooth edges and alpha support"""
        if alpha < 255:
            # Create surface with alpha
            temp_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            temp_surface.fill((*color, alpha))
            surface.blit(temp_surface, rect.topleft)
        else:
            if border_radius > 0:
                pygame.draw.rect(surface, color, rect, border_radius=border_radius)
            else:
                pygame.draw.rect(surface, color, rect)
    
    def draw_smooth_circle(self, surface: pygame.Surface, color: Tuple[int, int, int],
                          center: Tuple[int, int], radius: int, alpha: int = 255):
        """Draw circle with alpha support"""
        if alpha < 255:
            temp_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(temp_surface, (*color, alpha), (radius, radius), radius)
            surface.blit(temp_surface, (center[0] - radius, center[1] - radius))
        else:
            pygame.draw.circle(surface, color, center, radius)
