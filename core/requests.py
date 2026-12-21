# Connection Requests using Queue

from collections import deque

request_queue = deque()


# Send a connection request
def send_connection_request(sender, receiver):

    request = {
        "sender": sender,
        "receiver": receiver
    }

    request_queue.append(request)

    return "Connection request sent successfully!"


# Accept the oldest request
def accept_request():

    if not request_queue:
        return "No pending requests!"

    request = request_queue.popleft()

    return "Request accepted: " + request["sender"] + " -> " + request["receiver"]


# View pending requests
def view_requests():

    if not request_queue:
        return "No pending requests!"

    return list(request_queue)