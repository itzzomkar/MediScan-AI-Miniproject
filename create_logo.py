from PIL import Image, ImageDraw, ImageFont
import os

def create_mediscan_logo():
    # Create a new image with a transparent background
    width, height = 200, 80
    img = Image.new('RGBA', (width, height), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # Define colors
    primary_color = (40, 75, 99)  # Dark cyan
    secondary_color = (100, 149, 237)  # Cornflower blue
    
    # Draw a medical cross symbol
    cross_size = 30
    cross_x = 20
    cross_y = 25
    
    # Vertical bar of cross
    draw.rectangle([cross_x + 10, cross_y, cross_x + 20, cross_y + cross_size], fill=primary_color)
    # Horizontal bar of cross
    draw.rectangle([cross_x, cross_y + 10, cross_x + cross_size, cross_y + 20], fill=primary_color)
    
    # Add text
    try:
        # Try to use a better font if available
        font_large = ImageFont.truetype("arial.ttf", 24)
        font_small = ImageFont.truetype("arial.ttf", 16)
    except:
        # Fallback to default font
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Draw "MediScan" text
    draw.text((60, 20), "MediScan", fill=primary_color, font=font_large)
    draw.text((60, 45), "AI", fill=secondary_color, font=font_small)
    
    # Save the logo
    img.save('logo.png')
    print("Logo created successfully: logo.png")

if __name__ == "__main__":
    try:
        create_mediscan_logo()
    except ImportError:
        print("PIL (Pillow) is required to create the logo. Install it with: pip install Pillow")
        print("Alternatively, you can use the programmatic logo in the PDF generation.")
    except Exception as e:
        print(f"Error creating logo: {e}")
        print("Using programmatic logo in PDF generation instead.")
