from urllib.parse import urlparse

url = input("Enter sample URL: ")

domain = urlparse(url).netloc

if url.startswith("https://") and domain:
    print("Basic URL check passed")
else:
    print("Warning: Check this URL carefully")