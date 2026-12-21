# Student Profile Management

profiles = {}


# Create Student Profile
def create_profile(username, name, age, course, skills, bio):

    if username in profiles:
        return "Profile already exists!"

    profiles[username] = {
        "name": name,
        "age": age,
        "course": course,
        "skills": skills,
        "bio": bio
    }

    return "Profile created successfully!"


# View Student Profile
def view_profile(username):

    if username not in profiles:
        return "Profile not found!"

    return profiles[username]


# Update Student Profile
def update_profile(username, name, age, course, skills, bio):

    if username not in profiles:
        return "Profile not found!"

    profiles[username] = {
        "name": name,
        "age": age,
        "course": course,
        "skills": skills,
        "bio": bio
    }

    return "Profile updated successfully!"