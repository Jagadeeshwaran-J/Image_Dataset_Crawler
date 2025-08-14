from bing_image_downloader import downloader

# List of chocolate types to download images for
search_terms = [
    "KitKat chocolate",
    "Dairy Milk chocolate",
    "Munch chocolate",
    "Perk chocolate",
    "5star chocolate",
    "Milkybar chocolate"
]

# Download settings
LIMIT = 50  # Number of images per category
OUTPUT_DIR = "dataset"  # Folder to save all downloaded images
ADULT_FILTER_OFF = True
FORCE_REPLACE = False
TIMEOUT = 60

def download_chocolate_images():
    """
    Downloads images for each chocolate type specified in the search_terms list.
    """
    for term in search_terms:
        print(f"Downloading images for: {term}")
        downloader.download(
            term,
            limit=LIMIT,
            output_dir=OUTPUT_DIR,
            adult_filter_off=ADULT_FILTER_OFF,
            force_replace=FORCE_REPLACE,
            timeout=TIMEOUT,
            verbose=True
        )
    print("✅ Download complete! Images saved in the 'dataset' folder.")

if __name__ == "__main__":
    download_chocolate_images()
