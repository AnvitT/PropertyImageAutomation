"""Module for generating property descriptions using AI."""

import os
from pathlib import Path
from typing import Optional
from PIL import Image
from dotenv import load_dotenv

# Update import for new Gemini client
from google import genai

# Load environment variables
load_dotenv()


class DescriptionGenerator:
    """Generates property descriptions using Google's Gemini vision model."""

    def __init__(self):
        """Initialize the DescriptionGenerator with Gemini API."""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            print("⚠ Warning: GEMINI_API_KEY not found in .env file")
            print("  Using mock descriptions instead.")
            self.client = None
        else:
            self.client = genai.Client(api_key=api_key)

    def generate_description_ai(self, image_path: Path) -> str:
        """
        Generate property description using Google Gemini Vision API.

        Args:
            image_path: Path to property image

        Returns:
            Generated description string
        """
        try:
            # Load the image
            img = Image.open(image_path)
            img_bytes = img.tobytes()
            img_format = img.format.lower()
            img.seek(0)
            # Prepare image for Gemini API (as bytes)
            with open(image_path, "rb") as f:
                img_data = f.read()

            # Create the prompt
            prompt = """You are a real estate marketing expert. Analyze this property image and create a compelling, concise description (1-2 sentences, max 50 words) highlighting the key features and appeal. Focus on what makes this property attractive to potential buyers."""

            # Generate content with Gemini (using new API)
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                    {"role": "user", "parts": [
                        {"text": prompt},
                        {"inline_data": {"mime_type": f"image/{img_format}", "data": img_data}}
                    ]}
                ],
            )

            description = response.text.strip()
            return description

        except Exception as e:
            print(f"✗ Error generating AI description: {str(e)}")
            return self.generate_description_mock(image_path)

    def generate_description_mock(self, image_path: Path) -> str:
        """
        Generate mock description when API is not available.

        Args:
            image_path: Path to property image

        Returns:
            Mock description string
        """
        mock_descriptions = [
            "Stunning modern home with open-concept living spaces and premium finishes. Perfect for families seeking comfort and style.",
            "Bright and spacious living room featuring large windows and contemporary design. Ideal for entertaining guests.",
            "Gourmet kitchen with stainless steel appliances, granite countertops, and ample storage. A chef's dream come true.",
            "Luxurious master bedroom with abundant natural light and elegant decor. Your personal sanctuary awaits.",
            "Spa-like bathroom with modern fixtures and premium tile work. Relaxation meets sophistication.",
            "Beautiful property exterior with manicured landscaping and impressive curb appeal. Make this your dream home.",
        ]

        # Use filename to determine which description to use
        filename = image_path.name
        idx = int(''.join(filter(str.isdigit, filename)) or 1) - 1
        idx = idx % len(mock_descriptions)

        return mock_descriptions[idx]

    def generate_description(self, image_path: Path) -> str:
        """
        Generate property description (AI or mock).

        Args:
            image_path: Path to property image

        Returns:
            Generated description string
        """
        print(f"Generating description for: {image_path.name}...")

        if self.client:
            description = self.generate_description_ai(image_path)
        else:
            description = self.generate_description_mock(image_path)

        print(f"✓ Generated: {description[:60]}...")
        return description

    def generate_descriptions(self, image_paths: list) -> dict:
        """
        Generate descriptions for multiple images.

        Args:
            image_paths: List of paths to property images

        Returns:
            Dictionary mapping image paths to descriptions
        """
        descriptions = {}

        for path in image_paths:
            description = self.generate_description(path)
            descriptions[path] = description

        print(f"\n✓ Generated {len(descriptions)} descriptions")
        return descriptions