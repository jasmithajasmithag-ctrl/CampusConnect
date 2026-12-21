# Undo Operations using Stack

undo_stack = []


# Store an action
def add_action(action):

    undo_stack.append(action)

    return "Action stored successfully!"


# Undo the last action
def undo_action():

    if not undo_stack:
        return "No actions to undo!"

    last_action = undo_stack.pop()

    return "Undone action: " + last_action


# View recent actions
def view_actions():

    if not undo_stack:
        return "No actions available!"

    return undo_stack