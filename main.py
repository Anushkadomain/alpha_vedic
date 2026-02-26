import tkinter as tk
from tkinter import messagebox
import pyttsx3
import time
import threading
from firebase_admin import db

from otp_logic import vedic_otp
from ai_fraud import check_fraud
import firebase_config

engine = pyttsx3.init()

current_otp = ""

def speak(text):
    engine.say(text)
    engine.runAndWait()

def generate():
    global current_otp
    current_otp = vedic_otp()
    btn = tk.Button(
    root,
    text="Generate OTP",
    bg="#0d6efd",
    fg="white",
    activebackground="#0b5ed7",  # When clicked
    activeforeground="white",
    relief="raised",
    bd=3,
    font=("Arial", 12, "bold")
)

    if check_fraud(current_otp):
        messagebox.showwarning("Fraud Alert", "Suspicious OTP detected!")
        return

    db.reference("otps").push({"otp": current_otp})

    otp_label.config(text=current_otp)
    speak("Your OTP is " + current_otp)

    start_timer()

def start_timer():
    def countdown():
        for i in range(30,0,-1):
            timer_label.config(text=f"Valid for {i}s")
            time.sleep(1)
        timer_label.config(text="Expired")

    threading.Thread(target=countdown).start()

def verify():
    if entry.get() == current_otp:
        messagebox.showinfo("Success", "OTP Verified")
    else:
        messagebox.showerror("Error", "Wrong OTP")

root = tk.Tk()
root.title("Vedic OTP Generator")
btn = tk.Button(
    root,
    text="Generate OTP",
    bg="#0d6efd",
    fg="white",
    activebackground="#0b5ed7",  # When clicked
    activeforeground="white",
    relief="raised",
    bd=3,
    font=("Arial", 12, "bold")
)

tk.Button(root,text="Generate OTP",command=generate).pack()
btn = tk.Button(
    root,
    text="Generate OTP",
    bg="#0d6efd",
    fg="white",
    activebackground="#0b5ed7",  # When clicked
    activeforeground="white",
    relief="raised",
    bd=3,
    font=("Arial", 12, "bold")
)
otp_label = tk.Label(root,text="",font=("Arial",20))
otp_label.pack()

timer_label = tk.Label(root,text="")
timer_label.pack()

entry = tk.Entry(root)
entry.pack()

tk.Button(root,text="Verify OTP",command=verify).pack()

root.mainloop()