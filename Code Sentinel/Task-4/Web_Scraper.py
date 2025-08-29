# Task-4: Web Scraper

# Importing required libraries
import requests                      # To make HTTP requests
from bs4 import BeautifulSoup        # To parse and extract data from HTML pages


def fetch_headlines(url):
    # Send an HTTP GET request to the provided URL
    response = requests.get(url)

    # If the request fails (status code is not 200), print error and return empty list
    if response.status_code != 200:
        print("Failed! to fetch the Page")
        return []

    # Parse the webpage content using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Create an empty list to store headlines
    headlines = []

    # Loop through all <a> tags inside elements with class "titleline"
    for item in soup.select(".titleline a"):
        # Extract text from each link and add it to the list
        headlines.append(item.get_text())

    # Return the list of headlines
    return headlines


def display_headlines(headlines):
    # If the headlines list is empty, show message and exit
    if not headlines:
        print("No Headlines Found!")
        return

    # Print a header for clarity
    print(f"\n--- Latest Headlines ---")
    
    # Loop through headlines with numbering starting from 1
    for i, headline in enumerate(headlines, start=1):
        print(f"{i}.{headline}")


def main():
    # Define the URL to fetch headlines from
    url = "https://news.ycombinator.com"

    # Call fetch_headlines to get list of headlines
    headlines = fetch_headlines(url)

    # Call display_headlines to print them in console
    display_headlines(headlines)
    

# Ensures the script runs only when executed directly, not when imported
if __name__ == "__main__":
    main()
