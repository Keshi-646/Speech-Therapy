import tkinter as tk
from tkinter import messagebox
import pyttsx3
import pyaudio
import wave
import speech_recognition as sr

# Global variables
is_ready_to_record = False
words = ['HELLO', 'ICE CREAM', 'SOCK', 'SAND', 'SIT', 'RED', 'RUN', 'RABBIT', 'ROCKET', 'RAIN']
current_word_index = 0
practiced_words = []

# Function to pronounce a word using pyttsx3
def pronounce_word(word):
    engine = pyttsx3.init()
    engine.setProperty('rate', 120)  # Speed of speech
    engine.setProperty('volume', 2)  # Volume level
    engine.say(word)
    engine.runAndWait()

# Function to start recording the user's voice
def record_audio(filename):
    # Set up pyaudio stream to record
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16,
                    channels=1,
                    rate=16000,
                    input=True,
                    frames_per_buffer=1024)

    frames = []
    print("Recording...")
    for _ in range(0, int(16000 / 1024 * 5)):  # 5 seconds of audio
        data = stream.read(1024)
        frames.append(data)

    print("Recording finished.")
    stream.stop_stream()
    stream.close()
    p.terminate()

    # Save the recorded audio to a .wav file
    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
        wf.setframerate(16000)
        wf.writeframes(b''.join(frames))

# Function to evaluate the pronunciation
def check_pronunciation(filename):
    global current_word_index
    word = words[current_word_index]

    recognizer = sr.Recognizer()

    with sr.AudioFile(filename) as source:
        audio = recognizer.record(source)

    try:
        # Recognize the speech in the audio file
        recognized_text = recognizer.recognize_google(audio)
        print(f"Recognized Text: {recognized_text}")

        # Check if the recognized text matches the expected word
        if recognized_text.lower() == word.lower():
            messagebox.showinfo("Correct Pronunciation", f"Your pronunciation of '{word}' is correct!")
        else:
            messagebox.showerror("Incorrect Pronunciation",
                                 f"Your pronunciation of '{word}' is incorrect. Try again!")

        # Move to the next word after evaluation
        current_word_index += 1

        if current_word_index < len(words):
            finish_practice_and_record()

    except sr.UnknownValueError:
        messagebox.showerror("Speech Recognition Error", "Could not understand the audio.")
    except sr.RequestError:
        messagebox.showerror("Speech Recognition Error",
                             "Could not request results from the speech recognition service.")

# Updated finish_practice_and_record function
def finish_practice_and_record():
    global current_word_index
    if current_word_index < len(words):
        word = words[current_word_index]
        messagebox.showinfo("Ready to Record", f"Recording your attempt for '{word}'. Click OK to start.")

        # Wait for the user to click OK, then display mic icon for 5 seconds and record audio
        root.after(100, show_mic_icon)  # Delay to show the mic icon after the message box is dismissed

        # Record the user's pronunciation
        filename = f"{word}_attempt.wav"
        record_audio(filename)

        # Notify the user of the saved file
        messagebox.showinfo("Recording Saved", f"Your recording for '{word}' has been saved as '{filename}'.")

        # Check the pronunciation of the recorded file
        check_pronunciation(filename)

# Function to display the mic icon for 5 seconds
def show_mic_icon():
    try:
        mic_icon = tk.PhotoImage(file=r"C:\Users\VIJI STUDIO\Downloads\mic.png")  # Ensure the path is correct
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load microphone icon: {str(e)}")
        return

    # Create a button to display the mic image and record the user's attempt
    mic_button = tk.Button(root, image=mic_icon, command=lambda: record_audio(f"{words[current_word_index]}_attempt.wav"))
    mic_button.image = mic_icon  # Keep reference to the image to avoid garbage collection
    mic_button.pack(pady=20)

    # After 5 seconds, stop showing the mic icon and start recording
    root.after(5000, lambda: mic_button.destroy())  # Destroy the mic icon button after 5 seconds

# Function to display the words and allow pronunciation and practice
def open_speech_page():
    # Hide the registration page
    root.withdraw()

    # Create a new window (page)
    speech_window = tk.Toplevel(root)
    speech_window.title("Speech Therapy - INITIAL SOUND WORDS")
    speech_window.geometry("400x800")
    speech_window.configure(bg='LAVENDER')  # Set background color

    # Create buttons for each word
    for word in words:
        word_button = tk.Button(speech_window, text=word.capitalize(), command=lambda word=word: on_word_click(word),
                                font=('Arial', 14), bg='PALEGREEN', width=15)
        word_button.pack(pady=10)

    # Add a button to finish practice and start recording
    finish_button = tk.Button(speech_window, text="Finished Practicing - Initial Words",
                              command=finish_practice_and_record,
                              font=('Arial', 14), bg='orange', fg = 'black', width=30)
    finish_button.pack(pady=20)

def on_word_click(word):
    if word not in practiced_words:
        practiced_words.append(word)  # Add the word to the list of practiced words
    pronounce_word(word)

# Function to open the login page
def open_login_page():
    login_window = tk.Toplevel(root)
    login_window.title("Login Page")
    login_window.geometry("400x300")
    login_window.configure(bg='grey')  # Set background color

    label_email = tk.Label(login_window, text="Email:", font=('Arial', 14), bg='grey')
    label_email.pack(pady=10)
    entry_email_login = tk.Entry(login_window, font=('Arial', 14))
    entry_email_login.pack(pady=5)

    label_password = tk.Label(login_window, text="Password:", font=('Arial', 14), bg='grey')
    label_password.pack(pady=10)
    entry_password_login = tk.Entry(login_window, show="*", font=('Arial', 14))
    entry_password_login.pack(pady=5)

    login_button = tk.Button(login_window, text="Login",
                             command=lambda: login(entry_email_login.get(), entry_password_login.get()),
                             font=('Arial', 14), bg='red', fg='white')
    login_button.pack(pady=20)

# Function to handle login
def login(email, password):
    # Example check (you can replace this with real authentication)
    if email == "user@example.com" and password == "pass":
        messagebox.showinfo("Login Successful", f"Welcome back, {email}")
    else:
        messagebox.showerror("Login Failed", "Invalid email or password")

# Create the main window (registration page)
root = tk.Tk()
root.title("Registration Page")
root.geometry("400x600")  # Adjusted height for the reduced form
root.configure(bg='LAVENDER')  # Set background color

# Create labels and entries for registration
label_name = tk.Label(root, text="Name:", bg='LAVENDER', fg='black', font=('Arial', 18, 'bold'))
label_name.pack(pady=10)
entry_name = tk.Entry(root, font=('Arial', 16))
entry_name.pack(pady=5)

label_email = tk.Label(root, text="Email:", bg='LAVENDER', fg='black', font=('Arial', 18, 'bold'))
label_email.pack(pady=10)
entry_email = tk.Entry(root, bg='white', font=('Arial', 16))
entry_email.pack(pady=10)

label_password = tk.Label(root, text="Password:", bg='LAVENDER', fg='black', font=('Arial', 18, 'bold'))
label_password.pack(pady=10)
entry_password = tk.Entry(root, show="*", font=('Arial', 16))
entry_password.pack(pady=5)

label_phone = tk.Label(root, text="Phone No:", bg='LAVENDER', fg='black', font=('Arial', 18, 'bold'))
label_phone.pack(pady=10)
entry_phone = tk.Entry(root, font=('Arial', 16))
entry_phone.pack(pady=5)

# Create and place the register button
register_button = tk.Button(root, text="Register", command=open_speech_page, bg='white', fg='red', font=('Arial', 10),
                            width=10, height=1)
register_button.pack(pady=20)

# Create and place the already registered button
already_registered_button = tk.Button(root, text="Already Registered?", command=open_login_page, bg='white', fg='blue',
                                      font=('Arial', 10), width=15, height=1)
already_registered_button.pack(pady=10)

# Run the application
root.mainloop()