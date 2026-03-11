# my_brain.py
import datetime
import webbrowser
import os

def my_brain_answer(query: str):
    q = query.lower()

    # Greetings
    if "hello" in q or "hi" in q:
        return "Hello sir, I am ROCKY. how can I help you?"

    # Time
    if "time" in q:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The time is {now}"

    # Date
    if "date" in q:
        today = datetime.datetime.now().strftime("%d %B %Y")
        return f"Today's date is {today}"

    # Open apps
    if "open notepad" in q:
        os.system("notepad")
        return "Opening Notepad"

    if "open chrome" in q:
        os.system("start chrome")
        return "Opening Chrome"

    # Google search
    if "search" in q:
        search_text = q.replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={search_text}")
        return f"Searching for {search_text}"

    # Exit
    if "exit" in q or "quit" in q or "stop" in q:
        return "__EXIT__"

    # Default reply (human like)
    return "Sorry sir, I did not understand. Please try again."