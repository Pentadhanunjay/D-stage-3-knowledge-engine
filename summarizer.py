def summarize(contents):
    if not contents:
        return "No reliable English information found."

    combined = " ".join(contents).lower()

    knowledge_map = {
        "web development": ["web", "website", "django", "flask"],
        "automation and scripting": ["automation", "script", "automate"],
        "artificial intelligence and machine learning": ["ai", "machine learning", "deep learning"],
        "data science and analytics": ["data", "analysis", "pandas", "numpy"],
        "cybersecurity and hacking tools": ["security", "cyber", "hacking"],
        "desktop and game development": ["desktop", "game", "pygame", "tkinter"]
    }

    detected = []

    for topic, keywords in knowledge_map.items():
        if any(word in combined for word in keywords):
            detected.append(topic)

    if not detected:
        return (
            "Python is a general-purpose programming language widely used for "
            "automation, web development, data science, artificial intelligence, "
            "and building tools across many industries."
        )

    answer = "Python is commonly used for:\n"
    for topic in set(detected):
        answer += f"- {topic.capitalize()}\n"

    return answer
