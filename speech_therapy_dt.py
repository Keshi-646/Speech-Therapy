import tkinter as tk
from tkinter import messagebox
import pyttsx3
import pyaudio
import wave
import speech_recognition as sr  # For recognizing speech from recorded audio

# Global variables
is_ready_to_record = False
words = ['apple', 'ate', 'cat', 'bat', 'bait']
current_word_index = 0
practiced_words = []


# Function to pronounce a word using pyttsx3
def pronounce_word(word):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed of speech
    engine.setProperty('volume', 1)  # Volume level
    engine.say(word)
    engine.runAndWait()


# Function to start recording the user's voice
def record_voice():
    if current_word_index >= len(words):
        messagebox.showinfo("All words recorded", "You have completed recording all words!")
        return

    word = words[current_word_index]
    messagebox.showinfo("Recording", f"Recording your attempt at: {word}")
    filename = f"{word}_attempt.wav"
    record_audio(filename)


# Function to record audio using pyaudio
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

    messagebox.showinfo("Recording Finished", f"Your attempt has been recorded.")

    # Now, check if the pronunciation is correct
    check_pronunciation(filename)


# Function to check pronunciation using speech recognition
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

        # If there are more words, display mic icon to record the next word
        if current_word_index < len(words):
            show_mic_icon()

    except sr.UnknownValueError:
        messagebox.showerror("Speech Recognition Error", "Could not understand the audio.")
    except sr.RequestError:
        messagebox.showerror("Speech Recognition Error",
                             "Could not request results from the speech recognition service.")


# Function to allow the user to finish practicing all words and then record
def finish_practice_and_record():
    global is_ready_to_record, current_word_index
    # Start from the first word and show the mic icon
    current_word_index = 0
    messagebox.showinfo("Ready to Record", "You can now start recording your attempts.")

    # Show the mic icon to allow user to record their pronunciation
    show_mic_icon()


# Function to display the words and allow pronunciation and practice
def open_speech_page():
    # Hide the registration page
    root.withdraw()

    # Create a new window (page)
    speech_window = tk.Toplevel(root)
    speech_window.title("Speech Therapy - Word Practice")
    speech_window.geometry("400x400")

    # Create buttons for each word
    for word in words:
        word_button = tk.Button(speech_window, text=word.capitalize(), command=lambda word=word: on_word_click(word),
                                font=('Arial', 14), bg='lightblue', width=15)
        word_button.pack(pady=10)

    # Add a button to finish practice and start recording
    finish_button = tk.Button(speech_window, text="Finish Practice and Record", command=finish_practice_and_record,
                              font=('Arial', 14), bg='green', width=20)
    finish_button.pack(pady=20)


def on_word_click(word):
    if word not in practiced_words:
        practiced_words.append(word)  # Add the word to the list of practiced words
    pronounce_word(word)


def show_mic_icon():
    # This will display the microphone icon and button for recording after practice
    try:
        mic_icon = tk.PhotoImage(file=r"C:\Users\VIJI STUDIO\Downloads\mic.png")  # Ensure the path is correct
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load microphone icon: {str(e)}")
        return

    # Create a button to display the mic image and record the user's attempt
    mic_button = tk.Button(root, image=mic_icon, command=record_voice)
    mic_button.image = mic_icon  # Keep reference to the image to avoid garbage collection
    mic_button.pack(pady=20)


# Function to open the login page
def open_login_page():
    login_window = tk.Toplevel(root)
    login_window.title("Login Page")
    login_window.geometry("400x300")

    label_email = tk.Label(login_window, text="Email:", font=('Arial', 14))
    label_email.pack(pady=10)
    entry_email_login = tk.Entry(login_window, font=('Arial', 14))
    entry_email_login.pack(pady=5)

    label_password = tk.Label(login_window, text="Password:", font=('Arial', 14))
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


# Function to go back (close registration window)
def go_back(event):
    root.destroy()  # Close the registration window


# Create the main window (registration page remains exactly as you initially provided)
root = tk.Tk()
root.title("Registration Page")
root.geometry("400x700")  # Adjusted height for the reduced form
root.configure(bg='white')

# Create an arrow label at the top
arrow_label = tk.Label(root, text="←", bg='white', fg='red', font=('Arial', 24), cursor="hand2")
arrow_label.pack(pady=10, anchor='nw')  # Align it to the top-left corner
arrow_label.bind("<Button-1>", go_back)  # Bind the click event to go_back function

# Create labels and entries for registration
label_name = tk.Label(root, text="Name:", bg='white', fg='black', font=('Arial', 18, 'bold'))
label_name.pack(pady=10)
entry_name = tk.Entry(root, font=('Arial', 16))
entry_name.pack(pady=5)

label_email = tk.Label(root, text="Email:", bg='white', fg='black', font=('Arial', 18, 'bold'))
label_email.pack(pady=10)
entry_email = tk.Entry(root, font=('Arial', 16))
entry_email.pack(pady=5)

label_password = tk.Label(root, text="Password:", bg='white', fg='black', font=('Arial', 18, 'bold'))
label_password.pack(pady=10)
entry_password = tk.Entry(root, show="*", font=('Arial', 16))
entry_password.pack(pady=5)

label_phone = tk.Label(root, text="Phone No:", bg='white', fg='black', font=('Arial', 18, 'bold'))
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
