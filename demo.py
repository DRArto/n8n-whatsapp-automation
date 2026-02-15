#!/usr/bin/env python3
"""
Digital Bouquet Creator - Demo Script
Creates a sample bouquet to demonstrate the application
"""

import json
import math
import random
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle, Polygon
from matplotlib.transforms import Affine2D

# Load flower library
with open('flowers.json', 'r') as f:
    FLOWER_LIBRARY = json.load(f)

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) / 255.0 for i in (0, 2, 4))

def draw_flower(ax, flower, x, y, rotation=0, scale=1.0):
    """Draw a single flower"""
    color = hex_to_rgb(flower['color'])
    center_color = hex_to_rgb(flower.get('center_color', '#FFD700'))
    base_size = flower.get('size', 2.0) * scale
    
    if flower['type'] in ['rose', 'tulip', 'sunflower', 'daisy', 'dahlia', 'small', 'spike']:
        # Draw petals
        num_petals = flower.get('petals', 6)
        for i in range(num_petals):
            angle = (2 * math.pi * i / num_petals) + math.radians(rotation)
            petal_x = x + base_size * 0.6 * math.cos(angle)
            petal_y = y + base_size * 0.6 * math.sin(angle)
            
            petal = Ellipse(
                (petal_x, petal_y),
                width=base_size * 0.8,
                height=base_size * 0.4,
                angle=math.degrees(angle),
                facecolor=color,
                edgecolor='black',
                linewidth=0.5,
                alpha=0.9
            )
            ax.add_patch(petal)
        
        # Draw center
        center = Circle((x, y), base_size * 0.4, facecolor=center_color, 
                       edgecolor='black', linewidth=0.5, zorder=100)
        ax.add_patch(center)
    
    elif flower['type'] == 'leaf':
        # Draw leaf shape
        leaf_points = [
            (x, y + base_size),
            (x + base_size * 0.5, y),
            (x, y - base_size),
            (x - base_size * 0.5, y),
        ]
        leaf = Polygon(leaf_points, facecolor=color, edgecolor='darkgreen', 
                      linewidth=1, alpha=0.8)
        t = Affine2D().rotate_deg_around(x, y, rotation) + ax.transData
        leaf.set_transform(t)
        ax.add_patch(leaf)
    
    # Draw stem
    if flower['type'] != 'leaf':
        stem_color = hex_to_rgb('#228B22')
        stem_length = base_size * 3
        stem_angle = math.radians(rotation + 270)
        stem_end_x = x + stem_length * math.cos(stem_angle)
        stem_end_y = y + stem_length * math.sin(stem_angle)
        ax.plot([x, stem_end_x], [y, stem_end_y], color=stem_color, 
               linewidth=2, zorder=1)

def create_demo_bouquet():
    """Create a demo bouquet"""
    print("Creating demo bouquet...")
    
    fig, ax = plt.subplots(figsize=(12, 10), facecolor='white')
    ax.set_xlim(-50, 50)
    ax.set_ylim(-50, 50)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Add title
    ax.text(0, 45, '🌸 Digital Bouquet Creator 🌸', 
           ha='center', fontsize=20, fontweight='bold', 
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # Create a beautiful arrangement
    arrangements = [
        # Center focal flowers
        ('focal_flowers', 'rose_red', 0, 0, 0, 1.2),
        ('focal_flowers', 'rose_pink', -8, 5, -30, 1.0),
        ('focal_flowers', 'rose_pink', 8, 5, 30, 1.0),
        ('focal_flowers', 'tulip_purple', -12, -5, -45, 0.9),
        ('focal_flowers', 'tulip_yellow', 12, -5, 45, 0.9),
        ('focal_flowers', 'sunflower', 0, 10, 0, 0.8),
        ('focal_flowers', 'daisy_white', -15, 8, -60, 0.8),
        ('focal_flowers', 'daisy_white', 15, 8, 60, 0.8),
        
        # Filler flowers
        ('filler_flowers', 'baby_breath', -20, 0, 0, 1.2),
        ('filler_flowers', 'baby_breath', 20, 0, 0, 1.2),
        ('filler_flowers', 'lavender', -18, 12, -30, 1.0),
        ('filler_flowers', 'lavender', 18, 12, 30, 1.0),
        ('filler_flowers', 'wax_flower', -10, 15, 0, 1.0),
        ('filler_flowers', 'wax_flower', 10, 15, 0, 1.0),
        
        # Foliage around edges
        ('foliage', 'eucalyptus', -25, -8, -45, 1.3),
        ('foliage', 'eucalyptus', 25, -8, 45, 1.3),
        ('foliage', 'fern', -22, 18, -20, 1.2),
        ('foliage', 'fern', 22, 18, 20, 1.2),
        ('foliage', 'ivy', -28, 8, -90, 1.1),
        ('foliage', 'ivy', 28, 8, 90, 1.1),
    ]
    
    # Draw all flowers
    for category, flower_id, x, y, rotation, scale in arrangements:
        # Find the flower in library
        for flower in FLOWER_LIBRARY[category]:
            if flower['id'] == flower_id:
                draw_flower(ax, flower, x, y, rotation, scale)
                break
    
    # Add feature highlights
    features_text = """
    ✓ 100+ Elements Supported
    ✓ High-Performance Rendering
    ✓ Advanced Transform Controls
    ✓ Export High-Res PNG
    """
    ax.text(0, -42, features_text, ha='center', fontsize=10,
           bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
    
    plt.tight_layout()
    
    # Save
    output_file = 'demo_bouquet.png'
    plt.savefig(output_file, dpi=150, bbox_inches='tight', facecolor='white')
    print(f"✓ Demo bouquet saved to: {output_file}")
    
    plt.show()

if __name__ == '__main__':
    print("=" * 70)
    print("Digital Bouquet Creator - Demo")
    print("=" * 70)
    print()
    
    try:
        create_demo_bouquet()
        print("\n✓ Demo completed successfully!")
        print("\nThis demonstrates what you can create with the application.")
        print("To use the interactive version, run: jupyter notebook digital_bouquet.ipynb")
    except Exception as e:
        print(f"\n✗ Demo failed: {e}")
        print("\nMake sure matplotlib and numpy are installed:")
        print("  pip install matplotlib numpy")
