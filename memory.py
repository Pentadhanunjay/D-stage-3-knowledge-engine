# memory.py
memory = []

def save(query, answer):
    memory.append({
        "question": query,
        "knowledge": answer
    })

def show():
    return memory
