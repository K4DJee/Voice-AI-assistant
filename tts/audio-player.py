import pygame
import sys
import os

filepath=""
if len(sys.argv) > 1:
    filepath = sys.argv[1]
else:
    print("Error playing .wav")
    sys.exit(1)
    
if not os.path.exists(filepath):
    print(f"Error: file not found: {filepath}", file=sys.stderr)
    sys.exit(1)

pygame.mixer.init()
pygame.mixer.music.load(filepath)
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

print("Done!")