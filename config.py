"""Configuration settings for the property image automation workflow."""

import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).parent
DOWNLOADS_DIR = BASE_DIR / "downloads"
PROCESSED_DIR = BASE_DIR / "processed"
OUTPUT_DIR = BASE_DIR / "output"

# Create directories if they don't exist
DOWNLOADS_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Sample property image URLs (free stock images)
SAMPLE_IMAGE_URLS = [
    "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800",  # Modern house exterior
    "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=800",  # Living room
    "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",  # Kitchen
    "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=800",  # Bedroom
    "https://images.unsplash.com/photo-1600573472550-8090b5e0745e?w=800",  # Bathroom
    "https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?w=800",  # House exterior
]

# Image processing settings
IMAGE_SETTINGS = {
    "max_width": 1200,
    "max_height": 1200,
    "quality": 85,
    "format": "JPEG",
}

# Social media post template
SOCIAL_MEDIA_TEMPLATE = """
🏡 New Property Listing! 

{description}

📍 Location: [City, State]
💰 Price: $XXX,XXX
📞 Contact: (123) 456-7890

#RealEstate #Property #Home #ForSale #DreamHome
"""
