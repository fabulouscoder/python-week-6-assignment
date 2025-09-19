import os
import requests
from urllib.parse import urlparse
import sys

def fetch_image(url):
    try:
        # Create directory for fetched images
        os.makedirs("Fetched_Images", exist_ok=True)

        # Send request to get the image
        response = requests.get(url, stream=True, timeout=10)

        # Raise exception if response code is not 200
        response.raise_for_status()

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # if no filename in URL
            filename = "downloaded_image.jpg"

        # Build the full file path
        filepath = os.path.join("Fetched_Images", filename)

        # Save image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image successfully saved as: {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"⚠️ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Connection error. Please check your internet.")
    except requests.exceptions.Timeout:
        print("⚠️ Request timed out.")
    except Exception as err:
        print(f"⚠️ An error occurred: {err}")


if __name__ == "__main__":
    url = input("🌍 Enter the image URL: ").strip()
    fetch_image(url)
