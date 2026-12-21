import streamlit as st

from core import accounts, profiles, connections, search, storage, posts, undo, requests


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CampusConnect",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# LOAD DATA
# ==========================================

if "data_loaded" not in st.session_state:
    storage.load_data()
    st.session_state.data_loaded = True

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = None


# ==========================================
# HEADER
# ==========================================

st.title("🎓 CampusConnect")
st.caption("Connect. Learn. Grow Together.")

st.sidebar.title("Navigation")

pages = [
    "Home",
    "Register",
    "Login",
    "Profile",
    "Connections",
    "Posts",
    "Search",
    "Undo Operations"
]

page = st.sidebar.radio("Go to", pages)


# ==========================================
# LOGOUT
# ==========================================

if st.session_state.logged_in:

    st.sidebar.success(
        f"Logged in as {st.session_state.username}"
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.username = None

        st.rerun()


# ==========================================
# HOME
# ==========================================

if page == "Home":

    st.header("Welcome to CampusConnect!")

    st.write(
        "A student networking platform where you can connect "
        "with students, share posts, discover people and build friendships."
    )

    st.subheader("What you can do")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("👥 Connect with students")

    with col2:
        st.info("📝 Share your posts")

    with col3:
        st.info("🔍 Discover students")


# ==========================================
# REGISTER
# ==========================================

elif page == "Register":

    st.header("Create Your Account")

    username = st.text_input("Choose a username")

    password = st.text_input(
        "Choose a password",
        type="password"
    )

    if st.button("Register"):

        if username and password:

            result = accounts.register_user(username, password)

            st.write(result)

            if "successful" in str(result).lower():

                connections.add_student(username)
                search.insert_username(username)

                storage.save_data()

        else:
            st.warning("Please enter both username and password.")


# ==========================================
# LOGIN
# ==========================================

elif page == "Login":

    st.header("Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        result = accounts.login_user(username, password)

        st.write(result)

        if "successful" in str(result).lower():

            st.session_state.logged_in = True
            st.session_state.username = username

            st.rerun()


# ==========================================
# PROFILE
# ==========================================

elif page == "Profile":

    st.header("My Profile")

    if not st.session_state.logged_in:

        st.warning("Please login to view your profile.")

    else:

        username = st.session_state.username

        st.subheader("Create or Update Profile")

        name = st.text_input("Full Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            value=18
        )

        course = st.text_input("Course")
        skills = st.text_input("Skills")
        bio = st.text_area("About Me")

        if st.button("Save Profile"):

            profiles.create_profile(
                username,
                name,
                age,
                course,
                skills,
                bio
            )

            storage.save_data()

            st.success("Profile saved successfully!")

        st.divider()

        st.subheader("My Details")

        profile = profiles.view_profile(username)

        if isinstance(profile, dict):

            for key, value in profile.items():
                st.write(f"**{key.capitalize()}:** {value}")

        elif profile:
            st.info(profile)


# ==========================================
# CONNECTIONS
# ==========================================

elif page == "Connections":

    st.header("Student Connections")

    if not st.session_state.logged_in:

        st.warning("Please login to use connections.")

    else:

        username = st.session_state.username

        all_students = list(accounts.users.keys())

        other_students = [
            student for student in all_students
            if student != username
        ]

        # SEND REQUEST

        st.subheader("Send Connection Request")

        if other_students:

            selected_student = st.selectbox(
                "Choose a student",
                other_students,
                key="send_request_student"
            )

            if st.button("Send Request"):

                if selected_student in connections.view_connections(username):

                    st.warning("You are already connected.")

                else:

                    already_pending = any(
                        request["sender"] == username
                        and request["receiver"] == selected_student
                        for request in requests.request_queue
                    )

                    if already_pending:

                        st.warning("Request already sent.")

                    else:

                        result = requests.send_connection_request(
                            username,
                            selected_student
                        )

                        st.success(result)

                        undo.add_action(
                            f"request:{username}:{selected_student}"
                        )

                        storage.save_data()

        else:
            st.info("No other students are available.")

        st.divider()

        # PENDING REQUESTS

        st.subheader("Pending Connection Requests")

        received_requests = [
            request for request in requests.request_queue
            if request["receiver"] == username
        ]

        if received_requests:

            for request in received_requests:

                st.write(
                    f"👤 **{request['sender']}** wants to connect with you."
                )

            st.info(
                "Requests are processed in FIFO order "
                "(First In, First Out)."
            )

            if st.button("Accept Oldest Request"):

                accepted_request = None

                for index, request in enumerate(requests.request_queue):

                    if request["receiver"] == username:

                        accepted_request = request

                        del requests.request_queue[index]

                        break

                if accepted_request:

                    sender = accepted_request["sender"]

                    result = connections.send_request(
                        sender,
                        username
                    )

                    if "successful" in str(result).lower():

                        undo.add_action(
                            f"connection:{sender}:{username}"
                        )

                        st.success(
                            f"You are now connected with {sender}!"
                        )

                    else:
                        st.warning(result)

                    storage.save_data()

                    st.rerun()

        else:
            st.info("You have no pending requests.")

        st.divider()

        # MY CONNECTIONS

        st.subheader("My Connections")

        my_connections = connections.view_connections(username)

        if isinstance(my_connections, list) and my_connections:

            for student in my_connections:

                st.markdown(f"👤 **{student}**")
                st.divider()

        elif isinstance(my_connections, list):

            st.info("You haven't connected with anyone yet.")

        else:
            st.info(my_connections)

        # MUTUAL FRIENDS

        st.subheader("Mutual Friends")

        if other_students:

            other_student = st.selectbox(
                "Select a student to find mutual friends",
                other_students,
                key="mutual_student"
            )

            mutual = connections.mutual_friends(
                username,
                other_student
            )

            if isinstance(mutual, list) and mutual:

                for student in mutual:
                    st.markdown(f"👤 **{student}**")

            elif isinstance(mutual, list):

                st.info("No mutual friends found.")

            else:
                st.info(mutual)

        st.divider()

        # PEOPLE YOU MAY KNOW

        st.subheader("People You May Know")

        suggestions = connections.suggest_friends(username)

        if isinstance(suggestions, list) and suggestions:

            for student in suggestions:

                st.markdown(f"👤 **{student}**")
                st.divider()

        elif isinstance(suggestions, list):

            st.info("No suggestions available yet.")

        else:
            st.info(suggestions)

        # SHORTEST PATH

        st.divider()

        st.subheader("Shortest Connection Path (BFS)")

        if other_students:

            target = st.selectbox(
                "Find a path to",
                other_students,
                key="bfs_student"
            )

            if st.button("Find Path"):

                path = connections.shortest_path(
                    username,
                    target
                )

                if isinstance(path, list) and path:

                    st.success("Connection path found!")

                    st.markdown(" ➜ ".join(path))

                elif isinstance(path, list):

                    st.warning("No connection path found.")

                else:
                    st.info(path)


# ==========================================
# POSTS
# ==========================================

elif page == "Posts":

    st.header("Student Posts")

    if not st.session_state.logged_in:

        st.warning("Please login to create and view posts.")

    else:

        username = st.session_state.username

        # CREATE POST

        st.subheader("Create a Post")

        content = st.text_area(
            "What's on your mind?",
            key="new_post_content"
        )

        if st.button("Publish Post"):

            if content.strip():

                result = posts.create_post(username, content)

                if "successfully" in str(result).lower():

                    undo.add_action(
                        f"post:{username}:{posts.post_id - 1}"
                    )

                    storage.save_data()

                    st.success("Your post has been published!")

                    st.rerun()

                else:
                    st.warning(result)

            else:
                st.warning("Please write something before publishing.")

        st.divider()

        # ALL POSTS

        st.subheader("All Posts")

        all_posts = posts.get_all_posts()

        if all_posts:

            for post in all_posts:

                st.markdown(f"**👤 {post['username']}**")

                st.write(post["content"])

                st.caption(f"Post ID: {post['post_id']}")

                st.divider()

        else:
            st.info("No posts available yet.")

        # MY POSTS

        st.subheader("My Posts")

        my_posts = posts.get_my_posts(username)

        if my_posts:

            for post in my_posts:

                st.markdown(f"**👤 {post['username']}**")

                st.write(post["content"])

                st.caption(f"Post ID: {post['post_id']}")

                if st.button(
                    "🗑️ Delete Post",
                    key=f"delete_{post['post_id']}"
                ):

                    result = posts.delete_post(
                        post["post_id"],
                        username
                    )

                    if "successfully" in str(result).lower():

                        storage.save_data()

                        st.success(result)

                        st.rerun()

                    else:
                        st.warning(result)

                st.divider()

        else:
            st.info("You haven't published any posts yet.")

        # LATEST NEWS FEED

        st.subheader("Latest News Feed")

        latest_posts = posts.get_latest_feed()

        if latest_posts:

            for post in latest_posts:

                st.markdown(f"**👤 {post['username']}**")

                st.write(post["content"])

                st.divider()

        else:
            st.info("No posts in your feed yet.")


# ==========================================
# SEARCH
# ==========================================

elif page == "Search":

    st.header("Find Students")

    prefix = st.text_input(
        "Enter the beginning of a username"
    )

    if st.button("Search"):

        results = search.search_prefix(prefix)

        if results:

            for student in results:

                st.markdown(f"👤 **{student}**")
                st.divider()

        else:
            st.info("No students found.")


# ==========================================
# UNDO OPERATIONS USING STACK
# ==========================================

elif page == "Undo Operations":

    st.header("Undo Operations")

    if not st.session_state.logged_in:

        st.warning("Please login to use Undo Operations.")

    else:

        username = st.session_state.username

        st.subheader("Recent Actions")

        if undo.undo_stack:

            for action in reversed(undo.undo_stack):

                st.write(f"↩️ {action}")

            st.divider()

            if st.button("Undo Last Action"):

                last_action = undo.undo_stack[-1]

                # UNDO CONNECTION

                if last_action.startswith("connection:"):

                    parts = last_action.split(":")

                    sender = parts[1]
                    receiver = parts[2]

                    if (
                        sender in connections.connections
                        and receiver in connections.connections
                    ):

                        connections.connections[sender].discard(receiver)
                        connections.connections[receiver].discard(sender)

                        undo.undo_stack.pop()

                        storage.save_data()

                        st.success("Last connection action undone!")

                        st.rerun()

                # UNDO POST

                elif last_action.startswith("post:"):

                    parts = last_action.split(":")

                    post_owner = parts[1]
                    post_number = int(parts[2])

                    if post_owner == username:

                        result = posts.delete_post(
                            post_number,
                            username
                        )

                        if "successfully" in str(result).lower():

                            undo.undo_stack.pop()

                            storage.save_data()

                            st.success("Last post action undone!")

                            st.rerun()

                        else:
                            st.warning(result)

                    else:
                        st.warning(
                            "You can only undo your own post action."
                        )

                # UNDO REQUEST

                elif last_action.startswith("request:"):

                    parts = last_action.split(":")

                    sender = parts[1]
                    receiver = parts[2]

                    if sender == username:

                        pending_index = None

                        for index, request in enumerate(
                            requests.request_queue
                        ):

                            if (
                                request["sender"] == sender
                                and request["receiver"] == receiver
                            ):

                                pending_index = index
                                break

                        if pending_index is not None:

                            del requests.request_queue[pending_index]

                            undo.undo_stack.pop()

                            storage.save_data()

                            st.success("Connection request undone!")

                            st.rerun()

                        else:

                            # Clear an outdated action if the request
                            # was already accepted or removed.

                            undo.undo_stack.pop()

                            storage.save_data()

                            st.info(
                                "This request was already processed. "
                                "The outdated undo action has been cleared."
                            )

                            st.rerun()

                    else:

                        st.warning(
                            "You can only undo your own request."
                        )

                else:

                    st.warning(
                        "This action cannot be automatically reversed."
                    )

        else:

            st.info("No actions available to undo.")