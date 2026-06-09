import tkinter as tk
from tkinter import scrolledtext
import random
from datetime import datetime
import json
import os

#import pyttsx3
import pyttsx3
import speech_recognition as sr

# DATA FILES


PROFILE_FILE = "profile.json"
TASKS_FILE = "tasks.json"

# Create files if missing
if not os.path.exists(PROFILE_FILE):
    with open(PROFILE_FILE, "w") as f:
        json.dump({"name": "", "age": "", "city": ""}, f)

if not os.path.exists(TASKS_FILE):
    with open(TASKS_FILE, "w") as f:
        json.dump([], f)


# LOAD DATA


with open(PROFILE_FILE, "r") as f:
    profile = json.load(f)

with open(TASKS_FILE, "r") as f:
    tasks = json.load(f)


# VARIABLES


chat_count = 0

quotes = [
    "Success is the sum of small efforts repeated daily.",
    "Dream big. Start small. Act now.",
    "Believe in yourself and keep moving forward.",
    "Every expert was once a beginner.",
    "Your only limit is your mindset.",
    "Small progress is still progress.",
    "The future depends on what you do today.",
    "Don't watch the clock; do what it does. Keep going.",
    "Success doesn't come from comfort zones.",
    "Stay positive, work hard, make it happen.",
    "Learning never exhausts the mind.",
    "The best way to predict the future is to create it.",
    "Mistakes are proof that you are trying.",
    "Push yourself because no one else will do it for you.",
    "Consistency beats motivation.",
    "Difficult roads often lead to beautiful destinations.",
    "Every day is a new opportunity to grow.",
    "You are capable of amazing things.",
    "Never stop learning because life never stops teaching.",
    "Hard work beats talent when talent doesn't work hard."
]

jokes = [
    "Why do programmers hate nature? Too many bugs!",
    "Why was Python sad? Because it had too many exceptions.",
    "Why did the computer sneeze? It caught a virus!",
    "Why do Java developers wear glasses? Because they can't C#.",
    "Why was the computer cold? It forgot to close its Windows.",
    "What do you call 8 hobbits? A hobbyte.",
    "Why was the math book sad? It had too many problems.",
    "Why did the programmer quit his job? He didn't get arrays.",
    "Why did the laptop go to therapy? It had too many tabs open.",
    "Why did the AI cross the road? To optimize the chicken's route.",
    "What is a programmer's favorite place? The Foo Bar.",
    "Why was the keyboard always tired? Too many shifts.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the smartphone need glasses? It lost all its contacts.",
    "Why was the internet so slow? It was having a buffering day.",
    "Why don't robots get scared? They have nerves of steel.",
    "Why did the coder bring a ladder? To reach the next level.",
    "How many programmers does it take to change a light bulb? None. That's a hardware problem.",
    "Why was the computer late? It had a hard drive.",
    "Why do AI models love school? They enjoy training sessions."
]

# Text To Speech

#engine = pyttsx3.init()

#engine.setProperty('rate', 170)
#engine.setProperty('volume', 1.0)

def speak(text):
        pass

# CHATBOT LOGIC


def chatbot_response(user):

    global chat_count
    chat_count += 1

    user = user.lower().strip()

    if user in ["hi", "hello", "hey"]:
        return random.choice([
            "Hello 👋",
            "Hi there 😊",
            "Welcome back!"
        ])

    elif "how are you" in user:
        return "I'm doing great 😊"

    elif user == "time":
        return datetime.now().strftime("%I:%M:%S %p")

    elif user == "date":
        return datetime.now().strftime("%d-%m-%Y")

    elif user == "motivate me":
        return random.choice(quotes)

    elif user == "joke":
        return random.choice(jokes)

    elif "sad" in user:
        return "Better days are ahead ❤️"

    elif "happy" in user:
        return "That's wonderful 😄"

    elif "stressed" in user:
        return "Take a short break and relax 💪"

    elif user.startswith("my name is"):
        profile["name"] = user.replace("my name is", "").title()

        with open(PROFILE_FILE, "w") as f:
            json.dump(profile, f, indent=4)

        return f"Nice to meet you {profile['name']}"

    elif user.startswith("my age is"):
        profile["age"] = user.replace("my age is", "").strip()

        with open(PROFILE_FILE, "w") as f:
            json.dump(profile, f, indent=4)

        return "Age saved successfully"

    elif user.startswith("i live in"):
        profile["city"] = user.replace("i live in", "").title()

        with open(PROFILE_FILE, "w") as f:
            json.dump(profile, f, indent=4)

        return "City saved successfully"

    elif user == "show profile":

        return (
            f"Name: {profile['name']}\n"
            f"Age: {profile['age']}\n"
            f"City: {profile['city']}"
        )

    elif user.startswith("add task"):

        task = user.replace("add task", "").strip()

        if task:
            tasks.append(task)

            with open(TASKS_FILE, "w") as f:
                json.dump(tasks, f, indent=4)

            return f"Task Added: {task}"

        return "Please enter a task."

    elif user == "show tasks":

        if not tasks:
            return "No tasks available."

        return "\n".join(
            [f"{i+1}. {task}" for i, task in enumerate(tasks)]
        )

    elif user.startswith("calculate"):

        try:
            expression = user.replace("calculate", "").strip()

            allowed = "0123456789+-*/(). "

            if all(char in allowed for char in expression):
                result = eval(expression)
                return f"Result = {result}"
            else:
                return "Invalid characters."

        except:
            return "Invalid expression."

    elif user == "stats":

        return (
            f"Questions Asked: {chat_count}\n"
            f"Tasks Added: {len(tasks)}"
        )

    elif user == "about":

        return """
SMART PERSONAL ASSISTANT

Features:
✅ Profile
✅ Tasks
✅ Calculator
✅ Motivation
✅ Jokes
✅ Statistics
✅ Chat History
"""

    elif user == "help":

        return """
Commands:

hello
time
date

my name is Mounika
my age is 19
i live in Guntur

show profile

motivate me
joke

add task Learn Python
show tasks

calculate 10+5

stats
about
"""

    else:
        return "Sorry, I don't understand."

#speech-to-text
def voice_input():

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            chat_box.insert(
                tk.END,
                "\n🎤 Listening...\n",
                "bot"
            )
            chat_box.see(tk.END)

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

            chat_box.insert(
                tk.END,
                "\n🔄 Recognizing...\n",
                "bot"
            )
            chat_box.see(tk.END)

            text = recognizer.recognize_google(audio)

            entry.delete(0, tk.END)
            entry.insert(0, text)

            chat_box.insert(
                tk.END,
                f"\n✅ You said: {text}\n",
                "bot"
            )

            chat_box.see(tk.END)

    except sr.WaitTimeoutError:
        chat_box.insert(
            tk.END,
            "\n❌ No speech detected.\n",
            "bot"
        )

    except sr.UnknownValueError:
        chat_box.insert(
            tk.END,
            "\n❌ Could not understand audio.\n",
            "bot"
        )

    except sr.RequestError:
        chat_box.insert(
            tk.END,
            "\n❌ Internet connection required.\n",
            "bot"
        )

    except Exception as e:
        chat_box.insert(
            tk.END,
            f"\n❌ Voice Error: {str(e)}\n",
            "bot"
        )

    chat_box.see(tk.END)


#clear chat
def clear_chat():

    chat_box.delete("1.0", tk.END)

    chat_box.insert(
        tk.END,
        "Bot: Chat Cleared Successfully\n",
        "bot"
    )

# SEND MESSAGE

def send_message():

    user_message = entry.get()

    if not user_message:
        return

    chat_box.insert(
        tk.END,
        f"\nYou: {user_message}\n",
        "user"
    )

    response = chatbot_response(user_message)

    speak(response)

    chat_box.insert(
    tk.END,
    f"Bot: {response}\n",
    "bot"
)


    with open("chat_history.txt", "a", encoding="utf-8") as f:
        f.write(f"You: {user_message}\n")
        f.write(f"Bot: {response}\n")

    entry.delete(0, tk.END)

    chat_box.see(tk.END)


# GUI


root = tk.Tk()
root.title("🤖 Smart Personal Assistant")
root.geometry("900x650")
root.configure(bg="#0b1320")

title = tk.Label(
    root,
    text="🤖 Smart Personal Assistant",
    font=("Arial", 18, "bold"),
    bg="#0b1320",
    fg="#00d4ff"
)

title.pack(pady=10)

chat_box = scrolledtext.ScrolledText(
    root,
    width=100,
    height=25,
    bg="#172033",
    fg="white",
    insertbackground="white",
    font=("Consolas", 11)
)

chat_box.pack(padx=10, pady=10)
chat_box.tag_config(
    "bot",
    foreground="#00d4ff"
)

chat_box.tag_config(
    "user",
    foreground="white"
)
chat_box.insert(
    tk.END,
    "Bot: Welcome!\nType 'help' to view commands.\n\n",
    "bot"
)
frame = tk.Frame(root, bg="#0b1320")
frame.pack(pady=10)

entry = tk.Entry(
    frame,
    width=60,
    font=("Arial", 12),
    bg="#172033",
    fg="white",
    insertbackground="white"
)

entry.pack(side=tk.LEFT, padx=5)

send_btn = tk.Button(
    frame,
    text="Send",
    command=send_message,
    bg="#00a8cc",
    fg="white",
    width=12,
    font=("Arial", 10, "bold")
)

voice_btn = tk.Button(
    frame,
    text="🎤",
    command=voice_input,
    bg="#00a8cc",
    fg="white",
    width=12,
    font=("Arial", 10, "bold")
)
voice_btn.pack(
    side=tk.LEFT,
    padx=5
)

send_btn.pack(side=tk.LEFT, padx=5)
clear_btn = tk.Button(
    frame,
    text="Clear",
    command=clear_chat,
    bg="#00a8cc",
    fg="white",
    width=5,
    font=("Arial", 10, "bold")
)

clear_btn.pack(
    side=tk.LEFT,
    padx=5
)
def on_enter(e):
    send_btn['bg'] = '#0088aa'

def on_leave(e):
    send_btn['bg'] = '#00a8cc'

send_btn.bind("<Enter>", on_enter)
send_btn.bind("<Leave>", on_leave)

root.bind("<Return>", lambda event: send_message())

root.mainloop()