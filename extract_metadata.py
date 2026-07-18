"""
Instagram Metadata OSINT Tool
Educational tool for extracting and analyzing EXIF metadata from images

Author: beefstew69luver-droid
Purpose: Learning about image metadata and geolocation analysis
"""

from PIL import Image
from PIL.ExifTags import TAGS
import piexif
import sys
from geopy.geocoders import Nominatim

def extract_exif(image_path):
    """
    Extract EXIF data from an image file
    
    Args:
        image_path (str): Path to the image file
        
    Returns:
        dict: Dictionary containing EXIF data
    """
    try:
        image = Image.open(image_path)
        exif_data = image.getexif()
        
        # If no EXIF data, return empty dict
        if not exif_data:
            return {}
        
        # Convert EXIF data to readable format
        extracted_data = {}
        for tag_id, value in exif_data.items():
            tag_name = TAGS.get(tag_id, tag_id)
            extracted_data[tag_name] = value
            
        return extracted_data
        
    except Exception as e:
        print(f"Error reading image: {e}")
        return {}

def extract_gps_data(image_path):
    """
    Extract GPS coordinates from image EXIF data
    
    Args:
        image_path (str): Path to the image file
        
    Returns:
        tuple: (latitude, longitude) or None if no GPS data
    """
    try:
        exif_dict = piexif.load(image_path)
        gps_ifd = exif_dict.get("GPS")
        
        if not gps_ifd:
            return None
        
        # Extract GPS coordinates
        gps_latitude = gps_ifd.get(piexif.GPSIFD.GPSLatitude)
        gps_longitude = gps_ifd.get(piexif.GPSIFD.GPSLongitude)
        gps_latitude_ref = gps_ifd.get(piexif.GPSIFD.GPSLatitudeRef)
        gps_longitude_ref = gps_ifd.get(piexif.GPSIFD.GPSLongitudeRef)
        
        if gps_latitude and gps_longitude:
            lat = convert_to_degrees(gps_latitude)
            lon = convert_to_degrees(gps_longitude)
            
            # Apply direction (N/S for latitude, E/W for longitude)
            if gps_latitude_ref and gps_latitude_ref[0].decode() == 'S':
                lat = -lat
            if gps_longitude_ref and gps_longitude_ref[0].decode() == 'W':
                lon = -lon
                
            return (lat, lon)
            
    except Exception as e:
        print(f"Error extracting GPS data: {e}")
        
    return None

def convert_to_degrees(gps_data):
    """
    Convert GPS coordinates to degrees format
    
    Args:
        gps_data: GPS data from EXIF
        
    Returns:
        float: Coordinate in degrees
    """
    degrees = gps_data[0][0] / gps_data[0][1]
    minutes = gps_data[1][0] / gps_data[1][1] / 60.0
    seconds = gps_data[2][0] / gps_data[2][1] / 3600.0
    
    return degrees + minutes + seconds

def get_location_from_coordinates(latitude, longitude):
    """
    Convert GPS coordinates to readable location name
    
    Args:
        latitude (float): Latitude coordinate
        longitude (float): Longitude coordinate
        
    Returns:
        str: Human-readable location name
    """
    try:
        geolocator = Nominatim(user_agent="instagram-metadata-osint")
        location = geolocator.reverse(f"{latitude}, {longitude}")
        return str(location)
    except Exception as e:
        return f"Could not determine location: {e}"

def analyze_image(image_path):
    """
    Main function to analyze an image and display all metadata
    
    Args:
        image_path (str): Path to the image file
    """
    print("\n" + "="*50)
    print("IMAGE METADATA ANALYSIS")
    print("="*50 + "\n")
    
    # Extract basic EXIF data
    exif_data = extract_exif(image_path)
    
    if not exif_data:
        print(f"No EXIF data found in {image_path}")
        print("Note: Many social media platforms remove EXIF data from uploaded images")
        return
    
    # Display file information
    print(f"File: {image_path}\n")
    
    # Display key EXIF information
    print("BASIC METADATA:")
    print("-" * 50)
    
    # DateTime
    datetime = exif_data.get('DateTime', 'Not available')
    print(f"Date/Time: {datetime}")
    
    # Camera Model
    model = exif_data.get('Model', 'Not available')
    print(f"Camera Model: {model}")
    
    # Software
    software = exif_data.get('Software', 'Not available')
    print(f"Software: {software}")
    
    # Try to extract GPS data
    print("\nGEOLOCATION DATA:")
    print("-" * 50)
    
    gps_coords = extract_gps_data(image_path)
    
    if gps_coords:
        latitude, longitude = gps_coords
        print(f"GPS Coordinates: {latitude:.6f}°N, {longitude:.6f}°E")
        
        # Try to get readable location
        location = get_location_from_coordinates(latitude, longitude)
        print(f"Location: {location}")
    else:
        print("No GPS data found in image")
        print("Tip: GPS data is usually only found in photos from smartphones or GPS-enabled cameras")
    
    print("\n" + "="*50)
    print("Analysis Complete!")
    print("="*50 + "\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_metadata.py <image_path>")
        print("Example: python extract_metadata.py photo.jpg")
        sys.exit(1)
    
    image_path = sys.argv[1]
    analyze_image(image_path)