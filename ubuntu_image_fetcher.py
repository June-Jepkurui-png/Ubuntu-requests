import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    """Fetch and save a single image from the given URL."""

    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check Content-Type header before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image)")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL doesn’t end with a filename
            filename = "downloaded_image.jpg"

        # Generate hash of content to avoid duplicates
        file_hash = hashlib.md5(response.content).hexdigest()
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads
        for existing_file in os.listdir("Fetched_Images"):
            existing_path = os.path.join("Fetched_Images", existing_file)
            with open(existing_path, "rb") as f:
                if hashlib.md5(f.read()).hexdigest() == file_hash:
                    print(f"✓ Duplicate skipped: {filename}")
                    return

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for multiple URLs
    urls = input("Please enter one or more image URLs (comma separated): ")
    url_list = [u.strip() for u in urls.split(",") if u.strip()]

    for url in url_list:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
