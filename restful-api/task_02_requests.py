#!/usr/bin/python3
"""
This module provides functions to fetch post data from JSONPlaceholder
using the requests library, print post titles, and save posts to a CSV file.
"""
import csv

import requests


def fetch_and_print_posts():
    """
    Fetches all posts from JSONPlaceholder, prints the HTTP status code,
    and prints the title of each post if the request succeeds.
    """
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    print(f"Status Code: {response.status_code}")

    if response.status_code == 200:
        posts = response.json()
        for post in posts:
            print(post.get("title"))


def fetch_and_save_posts():
    """
    Fetches all posts from JSONPlaceholder and saves their id, title,
    and body fields into posts.csv if the request succeeds.
    """
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    if response.status_code == 200:
        posts = response.json()
        structured_posts = [
            {
                "id": post.get("id"),
                "title": post.get("title"),
                "body": post.get("body")
            }
            for post in posts
        ]

        fieldnames = ["id", "title", "body"]
        with open("posts.csv", mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(structured_posts)
