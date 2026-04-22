session_store = {}

def get_session(user_id):
    return session_store.get(user_id, {})

def update_session(user_id, data):
    session_store[user_id] = data