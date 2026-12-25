"""Automation tool: fetch data from a public API and write a dated log file."""
from datetime import datetime

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def generate_log(data):
    """Write each item in data to log_YYYYMMDD.txt and return the filename."""
    # Only lists are accepted
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Return a sample post from the API, or {} if the request fails."""
    import requests
    try:
        response = requests.get(API_URL, timeout=10)
        if response.status_code == 200:
            return response.json()
    except requests.RequestException as error:
        print(f"Request failed: {error}")
    return {}


def main():
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    generate_log([
        "User logged in",
        "User updated profile",
        "Report exported",
        f"Fetched post: {title}",
    ])


if __name__ == "__main__":
    main()