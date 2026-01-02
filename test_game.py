"""
Quick test script to check if the game initializes properly
"""
import sys
import os

# Prevent pygame from opening a window during test
os.environ['SDL_VIDEODRIVER'] = 'dummy'

try:
    import pygame
    print("✓ Pygame imported successfully")

    # Initialize pygame
    pygame.init()
    print("✓ Pygame initialized")

    # Try importing the game
    print("\nTesting game initialization...")

    # Mock display for testing
    from flying_car_game import DIFFICULTY_SETTINGS, GAP_SETTINGS

    print(f"✓ Difficulty settings loaded: {list(DIFFICULTY_SETTINGS.keys())}")
    print(f"✓ Gap settings loaded: {list(GAP_SETTINGS.keys())}")

    print("\n✅ Basic imports and settings are working!")
    print("\nNote: Full game test requires display. Run 'python flying_car_game.py' to play.")

except Exception as e:
    print(f"\n❌ Error during test: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
