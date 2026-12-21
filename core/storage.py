# Data Persistence using JSON

import json
import os
import heapq

from core import accounts, profiles, connections, posts, search, undo, requests


DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "campusconnect.json")


# Save all project data
def save_data():

    os.makedirs(DATA_FOLDER, exist_ok=True)

    data = {
        "users": {
            username: password.decode("utf-8")
            for username, password in accounts.users.items()
        },

        "profiles": profiles.profiles,

        "connections": {
            username: list(friends)
            for username, friends in connections.connections.items()
        },

        "posts": posts.posts,
        "post_id": posts.post_id,

        "undo_stack": undo.undo_stack,

        "request_queue": list(requests.request_queue)
    }

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

    return "Data saved successfully!"


# Load all project data
def load_data():

    if not os.path.exists(DATA_FILE):
        return "No saved data found!"

    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    accounts.users = {
        username: password.encode("utf-8")
        for username, password in data["users"].items()
    }

    profiles.profiles = data["profiles"]

    connections.connections = {
        username: set(friends)
        for username, friends in data["connections"].items()
    }

    posts.posts = data["posts"]
    posts.post_id = data["post_id"]

    posts.news_feed = [
        (-post["post_id"], post)
        for post in posts.posts
    ]

    heapq.heapify(posts.news_feed)

    undo.undo_stack = data["undo_stack"]

    requests.request_queue.clear()
    requests.request_queue.extend(data["request_queue"])

    search.student_trie = search.Trie()

    for username in accounts.users:
        search.student_trie.insert(username)

    return "Data loaded successfully!"