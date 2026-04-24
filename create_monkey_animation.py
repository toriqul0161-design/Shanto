from moviepy.editor import VideoClip
from PIL import Image, ImageDraw
import numpy as np
import math

def create_monkey_animation(duration=5, fps=30, output_file="monkey_animation.mp4"):
    """
    Creates an animated monkey video
    """
    width, height = 800, 600
    
def make_frame(t):
        # Create a new image
        img = Image.new('RGB', (width, height), color=(135, 206, 235))
        draw = ImageDraw.Draw(img)
        
        # Monkey position (moves across screen)
        monkey_x = int((width / duration) * t)
        monkey_y = height // 2
        
        # Draw ground
        draw.rectangle([0, height-100, width, height], fill=(34, 139, 34))
        
        # Monkey body
        body_x, body_y = monkey_x, monkey_y + 30
        draw.ellipse([body_x-25, body_y, body_x+25, body_y+60], fill=(180, 140, 100))
        
        # Monkey head
        head_x, head_y = monkey_x, monkey_y - 40
        draw.ellipse([head_x-35, head_y-40, head_x+35, head_y+30], fill=(200, 150, 120))
        
        # Ears
        draw.ellipse([head_x-50, head_y-50, head_x-30, head_y-20], fill=(180, 140, 100))
        draw.ellipse([head_x+30, head_y-50, head_x+50, head_y-20], fill=(180, 140, 100))
        
        # Face details
        draw.ellipse([head_x-20, head_y-15, head_x+20, head_y+15], fill=(220, 170, 140))
        
        # Eyes (blinking animation)
        eye_state = math.sin(t * 2 * math.pi) > 0.5
        if eye_state:
            draw.ellipse([head_x-15, head_y-10, head_x-5, head_y], fill=(0, 0, 0))
            draw.ellipse([head_x+5, head_y-10, head_x+15, head_y], fill=(0, 0, 0))
            # Pupils
            draw.ellipse([head_x-13, head_y-8, head_x-7, head_y-2], fill=(255, 255, 255))
            draw.ellipse([head_x+7, head_y-8, head_x+13, head_y-2], fill=(255, 255, 255))
        else:
            # Closed eyes
            draw.line([(head_x-15, head_y-5), (head_x-5, head_y-5)], fill=(0, 0, 0), width=3)
            draw.line([(head_x+5, head_y-5), (head_x+15, head_y-5)], fill=(0, 0, 0), width=3)
        
        # Nose
        draw.polygon([(head_x, head_y+5), (head_x-3, head_y+10), (head_x+3, head_y+10)], fill=(150, 100, 80))
        
        # Mouth
        draw.arc([head_x-10, head_y+5, head_x+10, head_y+20], 0, 180, fill=(100, 50, 30), width=2)
        
        # Arms
        arm_swing = math.sin(t * 4 * math.pi) * 20
        draw.ellipse([body_x-40, body_y+10, body_x-25, body_y+40], fill=(180, 140, 100))
        draw.ellipse([body_x+25, body_y+10, body_x+40, body_y+40], fill=(180, 140, 100))
        
        # Tail (swinging animation)
        tail_angle = math.sin(t * 3 * math.pi) * 30
        tail_end_x = monkey_x + math.cos(math.radians(tail_angle)) * 60
        tail_end_y = monkey_y + 80 + math.sin(math.radians(tail_angle)) * 60
        draw.line([(monkey_x, monkey_y+80), (tail_end_x, tail_end_y)], fill=(160, 120, 100), width=8)
        draw.ellipse([tail_end_x-8, tail_end_y-8, tail_end_x+8, tail_end_y+8], fill=(160, 120, 100))
        
        # Legs
        draw.ellipse([body_x-20, body_y+55, body_x-5, body_y+85], fill=(180, 140, 100))
        draw.ellipse([body_x+5, body_y+55, body_x+20, body_y+85], fill=(180, 140, 100))
        
        # Feet
        draw.ellipse([body_x-25, body_y+80, body_x+25, body_y+95], fill=(160, 120, 100))
        
        return np.array(img)
    
    # Create video clip
    print(f"Creating {duration} second video at {fps} FPS...")
    clip = VideoClip(make_frame, duration=duration)
    
    # Write to file
    clip.write_videofile(output_file, fps=fps, verbose=False, logger=None)
    print(f"✅ Video saved as {output_file}")

if __name__ == "__main__":
    create_monkey_animation(duration=5, fps=30, output_file="monkey_animation.mp4")