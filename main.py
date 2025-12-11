import requests

url = input("Enter the URL to shorten: ")

api_url = f"http://tinyurl.com/api-create.php?url={url}"

try:
    response = requests.get(api_url)
    short_url = response.text
    print("Short URL:", short_url)
except Exception as e:
    print("Error:", e)
