# image_fetcher.py
import os
import requests # type: ignore
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    url = input(" ")

    try:
        os.makedirs("Fetched_Images", exist_ok=True)

        headers = {"Users-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename or "." not in filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, 'wb') as file:
            file.write(response.content)

        print(f"\nSuccessfully fetched: {filename}")
        print("Saved at:", filepath)

    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch image: {e}")

if __name__ == "__main__":
     main()