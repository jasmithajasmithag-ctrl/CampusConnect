# ==========================================
# CAMPUSCONNECT - STUDENT POSTS MANAGEMENT
# ==========================================

import heapq


# ------------------------------------------
# GLOBAL DATA
# ------------------------------------------

posts = []
post_id = 1
news_feed = []


# ------------------------------------------
# CREATE A NEW POST
# ------------------------------------------

def create_post(username, content):

    global post_id

    if not username or not content or not content.strip():
        return "Post cannot be empty!"

    post = {
        "post_id": post_id,
        "username": username,
        "content": content.strip()
    }

    posts.append(post)

    heapq.heappush(
        news_feed,
        (-post_id, post)
    )

    post_id += 1

    return "Post created successfully!"


# ------------------------------------------
# VIEW ALL POSTS
# ------------------------------------------

def view_posts():

    if not posts:
        return []

    return sorted(
        posts,
        key=lambda post: post["post_id"],
        reverse=True
    )


def get_all_posts():

    return view_posts()


# ------------------------------------------
# VIEW POSTS BY A PARTICULAR STUDENT
# ------------------------------------------

def user_posts(username):

    result = []

    for post in posts:

        if post["username"] == username:
            result.append(post)

    return sorted(
        result,
        key=lambda post: post["post_id"],
        reverse=True
    )


def get_my_posts(username):

    return user_posts(username)


# ------------------------------------------
# DISPLAY LATEST NEWS FEED USING HEAP
# ------------------------------------------

def display_news_feed():

    if not news_feed:
        return []

    return [
        item[1]
        for item in sorted(news_feed)
    ]


def get_latest_feed():

    return display_news_feed()


# ------------------------------------------
# SEARCH POSTS
# ------------------------------------------

def search_posts(keyword):

    if not keyword:
        return []

    result = []

    keyword = keyword.lower()

    for post in posts:

        if keyword in post["content"].lower():
            result.append(post)

    return result


# ------------------------------------------
# DELETE A POST
# ------------------------------------------

def delete_post(post_id_to_delete, username):

    global posts
    global news_feed

    for post in posts:

        if (
            post["post_id"] == post_id_to_delete
            and post["username"] == username
        ):

            posts.remove(post)

            news_feed = [
                item for item in news_feed
                if item[1]["post_id"] != post_id_to_delete
            ]

            heapq.heapify(news_feed)

            return "Post deleted successfully!"

    return "Post not found or you cannot delete this post!"


# ------------------------------------------
# COUNT TOTAL POSTS
# ------------------------------------------

def total_posts():

    return len(posts)


# ------------------------------------------
# COUNT POSTS BY A STUDENT
# ------------------------------------------

def count_user_posts(username):

    count = 0

    for post in posts:

        if post["username"] == username:
            count += 1

    return count


# ------------------------------------------
# GET A POST USING POST ID
# ------------------------------------------

def get_post_by_id(search_id):

    for post in posts:

        if post["post_id"] == search_id:
            return post

    return None


# ------------------------------------------
# GET RECENT POSTS
# ------------------------------------------

def recent_posts(limit=5):

    return view_posts()[:limit]


# ------------------------------------------
# DISPLAY POST STATISTICS
# ------------------------------------------

def post_statistics():

    statistics = {}

    for post in posts:

        username = post["username"]

        if username not in statistics:
            statistics[username] = 0

        statistics[username] += 1

    return statistics