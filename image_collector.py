"""Module for collecting property images from URLs."""

import requests
from pathlib import Path
from typing import List
import time


class ImageCollector:
    """Collects images from provided URLs."""

    def __init__(self, download_dir: Path):
        """
        Initialize the ImageCollector.

        Args:
            download_dir: Directory to save downloaded images
        """
        self.download_dir = download_dir
        self.download_dir.mkdir(exist_ok=True)

    def download_image(self, url: str, filename: str) -> bool:
        """
        Download a single image from URL.

        Args:
            url: URL of the image
            filename: Name to save the image as

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            print(f"Downloading: {filename}...")
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            filepath = self.download_dir / filename
            with open(filepath, 'wb') as f:
                f.write(response.content)

            print(f"✓ Successfully downloaded: {filename}")
            return True

        except requests.exceptions.RequestException as e:
            print(f"✗ Failed to download {filename}: {str(e)}")
            return False

    def download_images(self, urls: List[str]) -> List[Path]:
        """
        Download multiple images from URLs.

        Args:
            urls: List of image URLs

        Returns:
            List of paths to successfully downloaded images
        """
        downloaded_files = []

        for idx, url in enumerate(urls, 1):
            filename = f"property_{idx}.jpg"
            if self.download_image(url, filename):
                downloaded_files.append(self.download_dir / filename)
            time.sleep(0.5)  # Be nice to servers

        print(f"\n✓ Downloaded {len(downloaded_files)} out of {len(urls)} images")
        return downloaded_files
