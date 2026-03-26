HATE_WORDS = ['kill', 'suicide', 'self-harm', 'bomb']

def moderate_text(text: str):
    low = text.lower()
    for w in HATE_WORDS:
        if w in low:
            return True, 'flagged for safety'
    if len(text.strip()) < 5:
        return True, 'too short'
    return False, ''
