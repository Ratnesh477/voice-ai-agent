from agent.tools import handle_intent
from memory.session import get_session, update_session

def process_request(text, lang):
    session = get_session("user1")

    # Simple intent detection (replace with LLM)
    if "book" in text:
        intent = "book"
    elif "cancel" in text:
        intent = "cancel"
    else:
        intent = "unknown"

    data = {
        "intent": intent,
        "text": text
    }

    update_session("user1", data)

    result = handle_intent(data)

    return result