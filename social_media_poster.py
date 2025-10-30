"""Module for preparing social media posts."""

from pathlib import Path
from typing import Dict
import json
from datetime import datetime


class SocialMediaPoster:
    """Prepares social media posts for property listings."""

    def __init__(self, output_dir: Path, template: str):
        """
        Initialize the SocialMediaPoster.

        Args:
            output_dir: Directory to save post content
            template: Template string for social media posts
        """
        self.output_dir = output_dir
        self.template = template
        self.output_dir.mkdir(exist_ok=True)

    def create_post(self, image_path: Path, description: str, post_number: int) -> Dict:
        """
        Create a social media post.

        Args:
            image_path: Path to the property image
            description: Property description
            post_number: Sequential post number

        Returns:
            Dictionary containing post data
        """
        post_text = self.template.format(description=description)

        post_data = {
            "post_number": post_number,
            "timestamp": datetime.now().isoformat(),
            "image_path": str(image_path),
            "description": description,
            "post_text": post_text,
            "status": "ready_to_post",
            "platforms": ["Facebook", "Instagram", "Twitter"]
        }

        return post_data

    def save_post(self, post_data: Dict, post_number: int) -> Path:
        """
        Save post data to JSON file.

        Args:
            post_data: Dictionary containing post data
            post_number: Sequential post number

        Returns:
            Path to saved JSON file
        """
        output_path = self.output_dir / f"post_{post_number}.json"

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(post_data, f, indent=2, ensure_ascii=False)

        return output_path

    def create_posts(self, descriptions: Dict[Path, str]) -> list:
        """
        Create multiple social media posts.

        Args:
            descriptions: Dictionary mapping image paths to descriptions

        Returns:
            List of paths to saved post files
        """
        posts = []

        print("\n" + "="*60)
        print("PREPARING SOCIAL MEDIA POSTS")
        print("="*60)

        for idx, (image_path, description) in enumerate(descriptions.items(), 1):
            print(f"\nPost {idx}:")
            print(f"  Image: {image_path.name}")
            print(f"  Description: {description}")

            post_data = self.create_post(image_path, description, idx)
            post_file = self.save_post(post_data, idx)
            posts.append(post_file)

            print(f"  ✓ Post saved to: {post_file.name}")

        return posts

    def generate_summary(self, posts: list) -> Path:
        """
        Generate a summary of all posts.

        Args:
            posts: List of paths to post files

        Returns:
            Path to summary file
        """
        summary_path = self.output_dir / "posts_summary.txt"

        with open(summary_path, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("PROPERTY SOCIAL MEDIA POSTS SUMMARY\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*60 + "\n\n")

            for post_file in posts:
                with open(post_file, 'r', encoding='utf-8') as pf:
                    post_data = json.load(pf)

                f.write(f"\nPOST {post_data['post_number']}\n")
                f.write("-" * 60 + "\n")
                f.write(f"Image: {Path(post_data['image_path']).name}\n")
                f.write(f"Description: {post_data['description']}\n")
                f.write(f"\nFull Post Text:\n{post_data['post_text']}\n")
                f.write("-" * 60 + "\n")

        print(f"\n✓ Summary saved to: {summary_path.name}")
        return summary_path
