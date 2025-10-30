# Project Submission: Property Image Automation

## 1. Short Description of Approach

**Overview:**

This project automates the collection, processing, and posting of property images for real estate listings. The workflow is organized into modular Python scripts, each handling a specific part of the process:

- `image_collector.py`: Downloads property images from specified sources.
- `image_processor.py`: Processes and enhances images (e.g., resizing, watermarking).
- `description_generator.py`: Generates property descriptions using image metadata or AI.
- `social_media_poster.py`: Automates posting of processed images and descriptions to social media platforms.
- `main.py`: Orchestrates the entire workflow, calling each module in sequence.
- `config.py`: Stores configuration settings such as API keys, file paths, and other parameters.

**Tools Used:**

- Python 3.x
- Standard libraries: `os`, `json`, etc.
- Third-party libraries (as listed in `requirements.txt`): e.g., `requests`, `Pillow`, `schedule`, `tweepy` (for Twitter), etc.

**Logic:**

1. Collect images and save them in the `downloads/` directory.
2. Process images and move them to the `processed/` directory.
3. Generate property descriptions for each image.
4. Post images and descriptions to social media.
5. Output logs and summaries in the `output/` directory.

---

## 2. GitHub Repo and Screenshots

- **GitHub Repo:**  
  https://github.com/AnvitT/PropertyImageAutomation.git

- **Screenshots:**  
  - ![Folder Structure](image.png)
  - ![Terminal output](image-1.png)
  - ![Terminal output](image-2.png)
  - ![Terminal output](image-3.png)
  - ![Terminal output](image-4.png)
  - ![Terminal output](image-5.png)
  - ![Terminal output](image-6.png)

  Post Summary Output:
  - [Post Summary Output](output/posts_summary.txt)


