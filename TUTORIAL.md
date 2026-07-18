# Getting Started Tutorial

Welcome to your first OSINT project! 🚀 This tutorial will guide you step-by-step.

## What You'll Learn

1. How to set up Python on your computer
2. How to clone a GitHub repository
3. How to run Python scripts
4. How image metadata works
5. How to analyze location data ethically

## Step 1: Install Python

### Windows
1. Go to https://www.python.org/downloads/
2. Download Python 3.10 or higher
3. Run the installer
4. **IMPORTANT:** Check the box "Add Python to PATH"
5. Click Install Now

### Mac
1. Go to https://www.python.org/downloads/
2. Download Python for Mac
3. Run the installer
4. Follow the instructions

### Check Installation
Open your command prompt/terminal and type:
```bash
python --version
```

You should see something like: `Python 3.10.0`

## Step 2: Clone This Repository

1. Open your terminal/command prompt
2. Go to where you want to save the project:
```bash
cd Desktop
```

3. Clone the repository:
```bash
git clone https://github.com/beefstew69luver-droid/instagram-metadata-osint.git
```

4. Enter the folder:
```bash
cd instagram-metadata-osint
```

## Step 3: Install Dependencies

Dependencies are extra Python libraries we need. Install them:

```bash
pip install -r requirements.txt
```

This installs:
- **Pillow** - For reading images
- **piexif** - For reading EXIF data
- **geopy** - For converting coordinates to locations

## Step 4: Run the Tool

Find an image on your computer with GPS data (usually from a phone camera).

Run the tool:
```bash
python extract_metadata.py path/to/your/image.jpg
```

Example:
```bash
python extract_metadata.py my_photo.jpg
```

## Understanding the Output

When you run the tool, you'll see:

```
==================================================
IMAGE METADATA ANALYSIS
==================================================

File: my_photo.jpg

BASIC METADATA:
--------------------------------------------------
Date/Time: 2024-01-15 14:30:45
Camera Model: iPhone 13 Pro
Software: iOS 17.2

GEOLOCATION DATA:
--------------------------------------------------
GPS Coordinates: 40.712776°N, -74.005974°E
Location: New York, New York, United States

==================================================
Analysis Complete!
==================================================
```

### What This Means

- **Date/Time:** When the photo was taken
- **Camera Model:** What device took the photo
- **GPS Coordinates:** The exact latitude and longitude where photo was taken
- **Location:** The human-readable place name

## Important Privacy Notes ⚠️

- **Only test this on your own photos**
- **Never analyze someone else's photos without permission**
- **Most social media (Instagram, Facebook, Twitter) removes this data** when you upload
- **This is why privacy matters** - people often don't know their photos contain location data

## Try This Experiment

1. Take a photo with your phone camera
2. Upload it to Instagram
3. Download it back
4. Run this tool on the downloaded version
5. Notice how the GPS data is gone!

This shows how Instagram protects your privacy!

## Next Steps

Now that you understand metadata:
- Learn more about digital privacy
- Explore what other data is hidden in files
- Practice ethical hacking and security research
- Contribute improvements to this project on GitHub!

## Troubleshooting

### "ModuleNotFoundError: No module named 'PIL'"
Solution: Run `pip install -r requirements.txt` again

### "No GPS data found in image"
This is normal! Not all images have GPS data. Try:
- Photos from your phone camera
- Make sure location services were on when you took the photo

### "File not found"
Make sure you're in the correct folder and the image file exists

## Questions?

Check the README.md for more information!

Happy learning! 🎓