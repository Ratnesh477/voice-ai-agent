persistent_store = {}

def get_user(user_id):
    return persistent_store.get(user_id, {})

def save_user(user_id, data):
    persistent_store[user_id] = data