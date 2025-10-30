"""Module for processing and cleaning property images."""

from PIL import Image, ImageEnhance, ImageFilter
from pathlib import Path
from typing import Tuple, Dict
import os


class ImageProcessor:
    """Processes and cleans property images."""

    def __init__(self, processed_dir: Path, settings: Dict):
        """
        Initialize the ImageProcessor.

        Args:
            processed_dir: Directory to save processed images
            settings: Dictionary containing processing settings
        """
        self.processed_dir = processed_dir
        self.settings = settings
        self.processed_dir.mkdir(exist_ok=True)

    def resize_image(self, image: Image.Image, max_width: int, max_height: int) -> Image.Image:
        """
        Resize image while maintaining aspect ratio.

        Args:
            image: PIL Image object
            max_width: Maximum width
            max_height: Maximum height

        Returns:
            Resized PIL Image object
        """
        width, height = image.size
        aspect_ratio = width / height

        if width > max_width or height > max_height:
            if aspect_ratio > 1:
                # Width is larger
                new_width = max_width
                new_height = int(max_width / aspect_ratio)
            else:
                # Height is larger
                new_height = max_height
                new_width = int(max_height * aspect_ratio)

            image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)

        return image

    def enhance_image(self, image: Image.Image) -> Image.Image:
        """
        Enhance image quality (brightness, contrast, sharpness).

        Args:
            image: PIL Image object

        Returns:
            Enhanced PIL Image object
        """
        # Slightly increase brightness
        enhancer = ImageEnhance.Brightness(image)
        image = enhancer.enhance(1.1)

        # Slightly increase contrast
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(1.15)

        # Sharpen the image
        enhancer = ImageEnhance.Sharpness(image)
        image = enhancer.enhance(1.2)

        return image

    def process_image(self, input_path: Path) -> Path:
        """
        Process a single image: resize, enhance, compress.

        Args:
            input_path: Path to input image

        Returns:
            Path to processed image
        """
        try:
            print(f"Processing: {input_path.name}...")

            # Open image
            with Image.open(input_path) as img:
                # Convert to RGB if necessary (for PNG with transparency)
                if img.mode in ('RGBA', 'LA', 'P'):
                    rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    rgb_img.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                    img = rgb_img

                # Resize image
                img = self.resize_image(
                    img,
                    self.settings['max_width'],
                    self.settings['max_height']
                )

                # Enhance image
                img = self.enhance_image(img)

                # Save processed image
                output_path = self.processed_dir / f"processed_{input_path.stem}.jpg"
                img.save(
                    output_path,
                    format=self.settings['format'],
                    quality=self.settings['quality'],
                    optimize=True
                )

            # Get file sizes for comparison
            original_size = os.path.getsize(input_path) / 1024  # KB
            processed_size = os.path.getsize(output_path) / 1024  # KB

            print(f"✓ Processed: {input_path.name}")
            print(f"  Original size: {original_size:.2f} KB")
            print(f"  Processed size: {processed_size:.2f} KB")
            print(f"  Compression: {((original_size - processed_size) / original_size * 100):.1f}%")

            return output_path

        except Exception as e:
            print(f"✗ Failed to process {input_path.name}: {str(e)}")
            return None

    def process_images(self, image_paths: list) -> list:
        """
        Process multiple images.

        Args:
            image_paths: List of paths to input images

        Returns:
            List of paths to processed images
        """
        processed_files = []

        for path in image_paths:
            result = self.process_image(path)
            if result:
                processed_files.append(result)

        print(f"\n✓ Processed {len(processed_files)} out of {len(image_paths)} images")
        return processed_files
