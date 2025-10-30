"""
Property Image Automation Workflow

This script automates the process of:
1. Collecting property images from URLs
2. Processing and cleaning images (resizing, enhancement, compression)
3. Generating property descriptions using AI
4. Preparing content for social media posting
"""

import sys
from pathlib import Path

# Import our modules
from config import (
    DOWNLOADS_DIR,
    PROCESSED_DIR,
    OUTPUT_DIR,
    SAMPLE_IMAGE_URLS,
    IMAGE_SETTINGS,
    SOCIAL_MEDIA_TEMPLATE
)
from image_collector import ImageCollector
from image_processor import ImageProcessor
from description_generator import DescriptionGenerator
from social_media_poster import SocialMediaPoster


def print_banner():
    """Print a nice banner for the workflow."""
    print("\n" + "="*60)
    print("  PROPERTY IMAGE AUTOMATION WORKFLOW")
    print("="*60 + "\n")


def print_step(step_number: int, title: str):
    """Print a step header."""
    print("\n" + "-"*60)
    print(f"STEP {step_number}: {title}")
    print("-"*60)


def main():
    """Main workflow execution."""
    print_banner()

    try:
        # Step 1: Collect Images
        print_step(1, "COLLECTING PROPERTY IMAGES")
        collector = ImageCollector(DOWNLOADS_DIR)
        downloaded_images = collector.download_images(SAMPLE_IMAGE_URLS)

        if not downloaded_images:
            print("✗ No images were downloaded. Exiting.")
            sys.exit(1)

        # Step 2: Process Images
        print_step(2, "PROCESSING AND CLEANING IMAGES")
        processor = ImageProcessor(PROCESSED_DIR, IMAGE_SETTINGS)
        processed_images = processor.process_images(downloaded_images)

        if not processed_images:
            print("✗ No images were processed. Exiting.")
            sys.exit(1)

        # Step 3: Generate Descriptions
        print_step(3, "GENERATING PROPERTY DESCRIPTIONS")
        generator = DescriptionGenerator()
        descriptions = generator.generate_descriptions(processed_images)

        # Step 4: Prepare Social Media Posts
        print_step(4, "PREPARING SOCIAL MEDIA POSTS")
        poster = SocialMediaPoster(OUTPUT_DIR, SOCIAL_MEDIA_TEMPLATE)
        posts = poster.create_posts(descriptions)
        summary = poster.generate_summary(posts)

        # Final Summary
        print("\n" + "="*60)
        print("WORKFLOW COMPLETED SUCCESSFULLY!")
        print("="*60)
        print(f"\n📁 Results:")
        print(f"  - Downloaded images: {DOWNLOADS_DIR}")
        print(f"  - Processed images: {PROCESSED_DIR}")
        print(f"  - Social media posts: {OUTPUT_DIR}")
        print(f"  - Summary file: {summary}")
        print(f"\n✓ Total properties processed: {len(processed_images)}")
        print(f"✓ Posts ready for publication: {len(posts)}")
        print("\n" + "="*60 + "\n")

    except KeyboardInterrupt:
        print("\n\n⚠ Workflow interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ An error occurred: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
