"""
Professional Chess Piece Icon Generator
Creates beautiful SVG chess pieces for the professional UI
"""

import os
from xml.etree.ElementTree import Element, SubElement, tostring

def create_svg_piece(piece_type: str, color: str, size: int = 200) -> str:
    """Create an SVG chess piece"""
    
    # SVG root element
    svg = Element('svg')
    svg.set('width', str(size))
    svg.set('height', str(size))
    svg.set('viewBox', f'0 0 {size} {size}')
    svg.set('xmlns', 'http://www.w3.org/2000/svg')
    
    # Define colors
    if color == 'white':
        fill_color = '#F8F8F8'
        stroke_color = '#333333'
        shadow_color = '#CCCCCC'
    else:
        fill_color = '#333333'
        stroke_color = '#FFFFFF'
        shadow_color = '#111111'
    
    # Create gradient definitions
    defs = SubElement(svg, 'defs')
    
    # Main gradient
    gradient = SubElement(defs, 'radialGradient')
    gradient.set('id', f'{color}Gradient')
    gradient.set('cx', '0.3')
    gradient.set('cy', '0.3')
    
    stop1 = SubElement(gradient, 'stop')
    stop1.set('offset', '0%')
    stop1.set('stop-color', fill_color)
    
    stop2 = SubElement(gradient, 'stop')
    stop2.set('offset', '100%')
    if color == 'white':
        stop2.set('stop-color', '#E0E0E0')
    else:
        stop2.set('stop-color', '#1A1A1A')
    
    # Shadow gradient
    shadow_grad = SubElement(defs, 'radialGradient')
    shadow_grad.set('id', 'shadowGradient')
    
    shadow_stop1 = SubElement(shadow_grad, 'stop')
    shadow_stop1.set('offset', '0%')
    shadow_stop1.set('stop-color', shadow_color)
    shadow_stop1.set('stop-opacity', '0.5')
    
    shadow_stop2 = SubElement(shadow_grad, 'stop')
    shadow_stop2.set('offset', '100%')
    shadow_stop2.set('stop-opacity', '0')
    
    # Draw shadow
    shadow = SubElement(svg, 'ellipse')
    shadow.set('cx', str(size // 2 + 5))
    shadow.set('cy', str(size - 15))
    shadow.set('rx', str(size // 3))
    shadow.set('ry', '10')
    shadow.set('fill', 'url(#shadowGradient)')
    
    # Create piece based on type
    if piece_type == 'pawn':
        create_pawn(svg, size, fill_color, stroke_color)
    elif piece_type == 'rook':
        create_rook(svg, size, fill_color, stroke_color)
    elif piece_type == 'knight':
        create_knight(svg, size, fill_color, stroke_color)
    elif piece_type == 'bishop':
        create_bishop(svg, size, fill_color, stroke_color)
    elif piece_type == 'queen':
        create_queen(svg, size, fill_color, stroke_color)
    elif piece_type == 'king':
        create_king(svg, size, fill_color, stroke_color)
    
    return tostring(svg, encoding='unicode')

def create_pawn(svg, size, fill_color, stroke_color):
    """Create a pawn piece"""
    center_x = size // 2
    
    # Base
    base = SubElement(svg, 'ellipse')
    base.set('cx', str(center_x))
    base.set('cy', str(size - 40))
    base.set('rx', str(size // 4))
    base.set('ry', '15')
    base.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    base.set('stroke', stroke_color)
    base.set('stroke-width', '2')
    
    # Body
    body = SubElement(svg, 'ellipse')
    body.set('cx', str(center_x))
    body.set('cy', str(size - 80))
    body.set('rx', str(size // 6))
    body.set('ry', str(size // 4))
    body.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    body.set('stroke', stroke_color)
    body.set('stroke-width', '2')
    
    # Head
    head = SubElement(svg, 'circle')
    head.set('cx', str(center_x))
    head.set('cy', str(size // 2 - 20))
    head.set('r', str(size // 8))
    head.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    head.set('stroke', stroke_color)
    head.set('stroke-width', '2')

def create_rook(svg, size, fill_color, stroke_color):
    """Create a rook piece"""
    center_x = size // 2
    
    # Base
    base = SubElement(svg, 'rect')
    base.set('x', str(center_x - size // 4))
    base.set('y', str(size - 50))
    base.set('width', str(size // 2))
    base.set('height', '30')
    base.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    base.set('stroke', stroke_color)
    base.set('stroke-width', '2')
    
    # Tower body
    tower = SubElement(svg, 'rect')
    tower.set('x', str(center_x - size // 6))
    tower.set('y', str(size // 2))
    tower.set('width', str(size // 3))
    tower.set('height', str(size // 2 - 20))
    tower.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    tower.set('stroke', stroke_color)
    tower.set('stroke-width', '2')
    
    # Battlements
    for i in range(3):
        battlement = SubElement(svg, 'rect')
        x_pos = center_x - size // 6 + i * (size // 9)
        battlement.set('x', str(x_pos))
        battlement.set('y', str(size // 2 - 15))
        battlement.set('width', str(size // 18))
        battlement.set('height', '15')
        battlement.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
        battlement.set('stroke', stroke_color)
        battlement.set('stroke-width', '1')

def create_knight(svg, size, fill_color, stroke_color):
    """Create a knight piece"""
    center_x = size // 2
    
    # Base
    base = SubElement(svg, 'ellipse')
    base.set('cx', str(center_x))
    base.set('cy', str(size - 40))
    base.set('rx', str(size // 4))
    base.set('ry', '15')
    base.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    base.set('stroke', stroke_color)
    base.set('stroke-width', '2')
    
    # Horse head - simplified path
    path_data = f"M {center_x - 30} {size - 80} "
    path_data += f"Q {center_x - 20} {size // 2 - 30} {center_x} {size // 2 - 40} "
    path_data += f"Q {center_x + 20} {size // 2 - 20} {center_x + 30} {size // 2} "
    path_data += f"Q {center_x + 20} {size // 2 + 20} {center_x} {size - 80} Z"
    
    horse = SubElement(svg, 'path')
    horse.set('d', path_data)
    horse.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    horse.set('stroke', stroke_color)
    horse.set('stroke-width', '2')

def create_bishop(svg, size, fill_color, stroke_color):
    """Create a bishop piece"""
    center_x = size // 2
    
    # Base
    base = SubElement(svg, 'ellipse')
    base.set('cx', str(center_x))
    base.set('cy', str(size - 40))
    base.set('rx', str(size // 4))
    base.set('ry', '15')
    base.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    base.set('stroke', stroke_color)
    base.set('stroke-width', '2')
    
    # Body
    body = SubElement(svg, 'ellipse')
    body.set('cx', str(center_x))
    body.set('cy', str(size - 80))
    body.set('rx', str(size // 5))
    body.set('ry', str(size // 3))
    body.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    body.set('stroke', stroke_color)
    body.set('stroke-width', '2')
    
    # Mitre top
    mitre = SubElement(svg, 'path')
    mitre_data = f"M {center_x - 20} {size // 2 - 20} "
    mitre_data += f"L {center_x} {size // 2 - 60} "
    mitre_data += f"L {center_x + 20} {size // 2 - 20} Z"
    mitre.set('d', mitre_data)
    mitre.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    mitre.set('stroke', stroke_color)
    mitre.set('stroke-width', '2')
    
    # Cross on top
    cross_v = SubElement(svg, 'line')
    cross_v.set('x1', str(center_x))
    cross_v.set('y1', str(size // 2 - 70))
    cross_v.set('x2', str(center_x))
    cross_v.set('y2', str(size // 2 - 50))
    cross_v.set('stroke', stroke_color)
    cross_v.set('stroke-width', '3')

def create_queen(svg, size, fill_color, stroke_color):
    """Create a queen piece"""
    center_x = size // 2
    
    # Base
    base = SubElement(svg, 'ellipse')
    base.set('cx', str(center_x))
    base.set('cy', str(size - 40))
    base.set('rx', str(size // 3))
    base.set('ry', '15')
    base.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    base.set('stroke', stroke_color)
    base.set('stroke-width', '2')
    
    # Body
    body = SubElement(svg, 'ellipse')
    body.set('cx', str(center_x))
    body.set('cy', str(size - 90))
    body.set('rx', str(size // 4))
    body.set('ry', str(size // 2.5))
    body.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    body.set('stroke', stroke_color)
    body.set('stroke-width', '2')
    
    # Crown points
    crown_points = [
        (center_x, size // 2 - 50),  # Center highest
        (center_x - 25, size // 2 - 30),
        (center_x + 25, size // 2 - 30),
        (center_x - 40, size // 2 - 20),
        (center_x + 40, size // 2 - 20)
    ]
    
    for point in crown_points:
        crown_point = SubElement(svg, 'circle')
        crown_point.set('cx', str(point[0]))
        crown_point.set('cy', str(point[1]))
        crown_point.set('r', '8')
        crown_point.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
        crown_point.set('stroke', stroke_color)
        crown_point.set('stroke-width', '1')

def create_king(svg, size, fill_color, stroke_color):
    """Create a king piece"""
    center_x = size // 2
    
    # Base
    base = SubElement(svg, 'ellipse')
    base.set('cx', str(center_x))
    base.set('cy', str(size - 40))
    base.set('rx', str(size // 3))
    base.set('ry', '15')
    base.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    base.set('stroke', stroke_color)
    base.set('stroke-width', '2')
    
    # Body
    body = SubElement(svg, 'ellipse')
    body.set('cx', str(center_x))
    body.set('cy', str(size - 90))
    body.set('rx', str(size // 4))
    body.set('ry', str(size // 2.5))
    body.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    body.set('stroke', stroke_color)
    body.set('stroke-width', '2')
    
    # Crown
    crown = SubElement(svg, 'ellipse')
    crown.set('cx', str(center_x))
    crown.set('cy', str(size // 2 - 20))
    crown.set('rx', str(size // 5))
    crown.set('ry', '20')
    crown.set('fill', f'url(#{fill_color.replace("#", "")}Gradient)')
    crown.set('stroke', stroke_color)
    crown.set('stroke-width', '2')
    
    # Cross on top
    cross_v = SubElement(svg, 'line')
    cross_v.set('x1', str(center_x))
    cross_v.set('y1', str(size // 2 - 50))
    cross_v.set('x2', str(center_x))
    cross_v.set('y2', str(size // 2 - 20))
    cross_v.set('stroke', stroke_color)
    cross_v.set('stroke-width', '4')
    
    cross_h = SubElement(svg, 'line')
    cross_h.set('x1', str(center_x - 12))
    cross_h.set('y1', str(size // 2 - 40))
    cross_h.set('x2', str(center_x + 12))
    cross_h.set('y2', str(size // 2 - 40))
    cross_h.set('stroke', stroke_color)
    cross_h.set('stroke-width', '4')

def generate_all_pieces():
    """Generate all chess piece SVGs"""
    pieces_dir = "assets/pieces"
    os.makedirs(pieces_dir, exist_ok=True)
    
    piece_types = ['pawn', 'rook', 'knight', 'bishop', 'queen', 'king']
    colors = ['white', 'black']
    
    for color in colors:
        for piece_type in piece_types:
            svg_content = create_svg_piece(piece_type, color)
            filename = f"{color}_{piece_type}.svg"
            filepath = os.path.join(pieces_dir, filename)
            
            with open(filepath, 'w') as f:
                f.write(svg_content)
            
            print(f"Generated {filename}")
    
    print(f"All chess pieces generated in {pieces_dir}/")

if __name__ == "__main__":
    generate_all_pieces()
