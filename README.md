# Instagram Metadata OSINT Tool

**Educational tool for analyzing EXIF metadata from images to learn about geolocation analysis**

## What is this?

This tool helps you understand how **metadata** (hidden information) in images can reveal location data. It's useful for learning about digital forensics, privacy, and how much information our photos contain.

## What is EXIF Data?

EXIF (Exchangeable Image File Format) is information stored in photos like:
- **GPS coordinates** (latitude & longitude)
- **Camera model**
- **Date & time taken**
- **Altitude**
- **Direction the photo was facing**

Many social media platforms strip this data when you upload, but it's good to understand it exists!

## Features

- Extract EXIF metadata from image files
- Display GPS coordinates if available
- Convert coordinates to readable location format
- Educational learning about digital privacy

## Installation

### Requirements
- Python 3.7 or higher
- pip (Python package manager)

### Setup (on your computer)

1. Clone this repository:
```bash
git clone https://github.com/beefstew69luver-droid/instagram-metadata-osint.git
cd instagram-metadata-osint
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

```python
python extract_metadata.py path/to/your/image.jpg
```

## Example Output

```
=== Image Metadata Analysis ===
File: photo.jpg
Date Taken: 2024-01-15 14:30:45
Camera Model: iPhone 13 Pro
GPS Coordinates: 40.7128°N, 74.0060°W (New York City)
Altitude: 125 meters
```

## Educational Purpose

This tool is designed to:
- Learn how image metadata works
- Understand privacy implications
- Practice Python programming
- Explore OSINT techniques ethically

## Important Notes ⚠️

- **Only use this on images you have permission to analyze**
- **Respect privacy** - never analyze someone's photos without consent
- **Instagram strips EXIF data** when you upload, so this won't work on Instagram photos directly
- Use this for learning and authorized security research only

## License

MIT License - Free to learn and modify!

## Contributing

Have ideas? Found a bug? Feel free to contribute!

---

**Happy learning!** 🚀