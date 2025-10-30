# Property Image Automation Workflow

A Python-based automation system that collects, processes, and prepares property images for social media marketing.

## Features

✨ **Complete Automation Workflow:**
1. 📸 **Image Collection** - Downloads property images from URLs
2. 🎨 **Image Processing** - Resizes, enhances, and compresses images
3. 🤖 **AI Description Generation** - Creates compelling property descriptions
4. 📱 **Social Media Preparation** - Prepares ready-to-post content

## Requirements

- Python 3.8+
- Internet connection (for downloading images and AI descriptions)
- Google Gemini API key (optional - will use mock descriptions if not provided)

## Installation

1. **Clone or download this project**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables (optional):**
   - Copy `.env.example` to `.env`
   - Add your Google Gemini API key if you want AI-generated descriptions:
     ```
     GEMINI_API_KEY=your_api_key_here
     ```
   - Get a free API key at: https://makersuite.google.com/app/apikey
   - If you skip this, the system will use pre-written mock descriptions

## Usage

Simply run the main script:

```bash
python main.py
```

The workflow will:
1. Download 5-6 sample property images from Unsplash
2. Process each image (resize, enhance, compress)
3. Generate descriptions for each property
4. Create social media post files ready for publishing

## Output

The script creates three directories:

- **`downloads/`** - Original downloaded images
- **`processed/`** - Cleaned and optimized images
- **`output/`** - JSON files with post data and a summary text file

Each social media post includes:
- Property description
- Post text with hashtags
- Image path
- Timestamp
- Target platforms

## Project Structure

```
PropertyImageAutomation/
├── main.py                      # Main workflow script
├── config.py                    # Configuration settings
├── image_collector.py           # Image downloading module
├── image_processor.py           # Image processing module
├── description_generator.py     # AI description generator
├── social_media_poster.py       # Social media post creator
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore file
└── README.md                    # This file
```

## Customization

### Change Image Sources
Edit the `SAMPLE_IMAGE_URLS` list in `config.py` to use different image URLs.

### Adjust Image Processing
Modify the `IMAGE_SETTINGS` dictionary in `config.py`:
- `max_width` / `max_height` - Maximum dimensions
- `quality` - JPEG quality (1-100)
- `format` - Output format (JPEG, PNG, etc.)

### Customize Social Media Template
Edit the `SOCIAL_MEDIA_TEMPLATE` in `config.py` to change post format.

## Notes

- The script uses free stock images from Unsplash for demonstration
- AI descriptions require a Google Gemini API key (uses Gemini 1.5 Flash with vision)
- Gemini API is free for limited usage - perfect for this project!
- Without an API key, pre-written descriptions are used
- Images are compressed to reduce file size while maintaining quality
- Posts are prepared but not actually published (simulation mode)

## Future Enhancements

- [ ] Actual social media API integration (Facebook, Instagram, Twitter)
- [ ] Support for video content
- [ ] Batch scheduling of posts
- [ ] Multiple property listing formats
- [ ] Watermark addition
- [ ] More advanced image editing (background removal, virtual staging)

## License

MIT License - Feel free to use and modify as needed.

## Support

For issues or questions, please open an issue on the project repository.
