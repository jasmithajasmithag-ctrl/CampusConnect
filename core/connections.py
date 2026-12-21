# Student Connections using Graph

from collections import deque

connections = {}


def add_student(username):

    if username not in connections:
        connections[username] = set()

    return "Student added successfully!"


# Send connection request
def send_request(student1, student2):

    if student1 not in connections or student2 not in connections:
        return "Student not found!"

    if student1 == student2:
        return "Cannot connect with yourself!"

    if student2 in connections[student1]:
        return "Already connected!"

    connections[student1].add(student2)
    connections[student2].add(student1)

    return "Connection successful!"


# View connections
def view_connections(username):

    if username not in connections:
        return "Student not found!"

    return sorted(connections[username])


# Find mutual friends
def mutual_friends(student1, student2):

    if student1 not in connections or student2 not in connections:
        return "Student not found!"

    return sorted(
        connections[student1].intersection(connections[student2])
    )


# People You May Know
def suggest_friends(username):

    if username not in connections:
        return "Student not found!"

    suggestions = set()

    for friend in connections[username]:

        for suggested in connections[friend]:

            if suggested != username and suggested not in connections[username]:
                suggestions.add(suggested)

    return sorted(suggestions)


# Shortest Connection Path using BFS
def shortest_path(start, end):

    if start not in connections or end not in connections:
        return "Student not found!"

    if start == end:
        return [start]

    queue = deque([[start]])
    visited = {start}

    while queue:

        path = queue.popleft()
        current = path[-1]

        for friend in connections[current]:

            if friend not in visited:

                new_path = path + [friend]

                if friend == end:
                    return new_path

                visited.add(friend)
                queue.append(new_path)

    return "No connection path found!"