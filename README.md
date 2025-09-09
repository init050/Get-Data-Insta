# Instagram Follower Count Scraper

This is a Python script that scrapes Instagram to get the follower counts for a list of specified users. It uses the `instaloader` library to interact with Instagram's data.

## Project Overview

The Instagram Follower Count Scraper is a tool for quickly checking the follower numbers of multiple Instagram accounts. You provide a list of usernames, and the script will fetch the follower count for each one and display the results in descending order.

This script is useful for social media managers, marketers, or anyone who wants to track the popularity of Instagram accounts.

## Features

*   **Scrape follower counts:** Fetches the number of followers for any public Instagram account.
*   **Secure login:** Prompts for your Instagram username and password to log in securely.
*   **Sort by popularity:** Displays the accounts in descending order of their follower counts.
*   **Interactive input:** Asks for the usernames you want to track.

## Technologies Used

*   **Language:** Python
*   **Libraries:**
    *   [instaloader](https://instaloader.github.io/): A powerful library for scraping Instagram.
    *   [openpyxl](https://openpyxl.readthedocs.io/en/stable/): For working with Excel files (though the functionality is not fully implemented).

## Installation and Setup

To use this script, you'll need to have Python and pip installed. Follow these steps to get it running:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/init050/Get-Data-Insta.git
    cd Get-Data-Insta/followers Insta
    ```

2.  **Create a virtual environment and activate it:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install instaloader openpyxl
    ```

## How to Use

1.  **Navigate to the script directory:**
    ```bash
    cd Get-Data-Insta/followers Insta
    ```

2.  **Run the script:**
    ```bash
    python insta.py
    ```

3.  **Follow the prompts:**
    *   Enter your Instagram username and password.
    *   Enter the number of accounts you want to track.
    *   Enter the usernames of the accounts you want to track.

The script will then fetch the follower counts and print a sorted list to the console.

## Future Improvements

*   **Full Excel export:** The `xl.py` file suggests that there was an intention to export the data to an Excel file. This functionality could be completed to provide a more useful output format.
*   **Error handling:** Add more robust error handling to gracefully handle cases like incorrect login credentials or private accounts.
*   **GUI interface:** Create a simple graphical user interface to make the script more accessible to non-technical users.
*   **Data persistence:** Store the results in a database or a CSV file to track follower growth over time.
