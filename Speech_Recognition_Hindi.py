import os
import asyncio
from easygui import buttonbox
import speech_recognition as sr
import socket
from googletrans import Translator
import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk
from itertools import count
import matplotlib.pyplot as plt
import numpy as np
import string

# Set base directory
BASE_DIR = r"C:/Users/parth/Desktop/Speech-to-Indian-Sign-Language-Translator"

translator = Translator()

gif_lst = ['all the best', 'are you sick', 'any questions', 'are you angry', 'are you busy', 'are you hungry', 'be careful',
           'can we meet tomorrow', 'clean the room', 'did you eat lunch', 'did you finish homework', 'do you go to office', 'do you have money',
           'do you want something to drink', 'do you watch tv', 'dont worry', 'flower is beautiful',
           'good afternoon', 'good morning', 'good question', 'good evening', 'good night', 'happy journey', 'what do you want tea or coffee',
           'what is your name', 'how many people are in your family', 'i am a clerk', 'i am bored',
           'i am fine', 'i am sorry', 'i am thinking', 'i am tired', 'i dont understand anything', 'i go to a theatre', 'i love to shop',
           'i had to say something but i forgot', 'i have a headache', 'i like pink colour', 'lets go for lunch', 'my mother is a housewife',
           'nice to meet you', 'please dont smoke', 'open the door', 'call me later', 'please call the ambulance',
           'give me your pen', 'please wait for sometime', 'can i help you',
           'shall we go together tomorrow', 'sign language interpreter', 'sit down', 'stand up', 'take care', 'there was a traffic jam', 'wait I am thinking',
           'what are you doing', 'what is the problem', 'what is todays date', 'what does your father do', 'what is your job',
           'what is your age', 'what is your mobile number', 'what is your name', 'whats up', 'when is your interview', 'when will we go', 'where do you live',
           'where is the bathroom', 'where is the police station', 'you are wrong']

lst = list(string.ascii_lowercase)  # ['a', 'b', 'c', ..., 'z']

def is_connected():
    try:
        host = socket.gethostbyname("one.one.one.one")
        s = socket.create_connection((host, 80), 2)
        s.close()
        return True
    except:
        return False

def animate(aud1, aud):
    if aud1 in gif_lst:
        class ImageLabel(tk.Label):
            def load(self, img):
                if isinstance(img, str):
                    img = Image.open(img)
                self.loc = 0
                self.frames = []
                try:
                    for i in count(1):
                        self.frames.append(ImageTk.PhotoImage(img.copy()))
                        img.seek(i)
                except EOFError:
                    pass
                try:
                    self.delay = img.info['duration']
                except:
                    self.delay = 100
                if len(self.frames) == 1:
                    self.config(image=self.frames[0])
                else:
                    self.next_frame()

            def unload(self):
                self.config(image=None)
                self.frames = None

            def next_frame(self):
                if self.frames:
                    self.loc += 1
                    self.loc %= len(self.frames)
                    self.config(image=self.frames[self.loc])
                    self.after(self.delay, self.next_frame)

        root = tk.Tk()
        lbl = ImageLabel(root)
        lbl.pack()
        gif_path = os.path.join(BASE_DIR, "Indian_Speech_Language_GIFS", f"{aud1}.gif")
        lbl.load(gif_path)
        text = Text(root, height=5)
        text.insert(INSERT, aud)
        text.pack()
        Button(root, text="Quit", command=root.destroy).pack()
        root.mainloop()

    else:
        for i in range(len(aud1)):
            if aud1[i] in lst:
                image_path = os.path.join(BASE_DIR, "Alphabets", f"{aud1[i]}.jpg")
                if os.path.exists(image_path):  # Check if image exists
                    image = Image.open(image_path)
                    image_numpy = np.asarray(image)
                    plt.imshow(image_numpy)
                    plt.draw()
                    plt.text(530, -40, aud, fontsize=12)
                    plt.pause(0.8)
                    if i == len(aud1) - 1:
                        plt.pause(0.8)
                        plt.close()
                else:
                    print(f"Warning: Image for {aud1[i]} not found.")
            else:
                continue

async def takeCommandHindi():
    aud = ""
    if is_connected():
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 0.7
            audio = r.listen(source)
            try:
                print("Recognizing...")
                Query = r.recognize_google(audio, language="hi-IN")
                result = await translator.translate(Query, src="hi", dest="en")
                aud = result.text.lower().strip()
                print(f"Recognized: {aud}")
            except Exception as e:
                print(f"Error: {e}\nOops! Say That Again...")
                return
    else:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 0.7
            audio = r.listen(source)
            try:
                print("Recognizing...")
                Query = r.recognize_sphinx(audio)
                aud = Query.lower().strip()
                print(f"Recognized: {aud}")
            except sr.UnknownValueError:
                print("Oops! Say That Again...")
                return
            except sr.RequestError as e:
                print(f"Sphinx error: {e}")
                return

    # Remove punctuation
    aud1 = aud.translate(str.maketrans('', '', string.punctuation))
    animate(aud1, aud)

async def main():
    i = 0
    while True:
        sign_lang_image = os.path.join(BASE_DIR, "SignLanguage.png")

        if not os.path.exists(sign_lang_image):
            print(f"Error: Image file {sign_lang_image} does not exist.")
            return

        ch = ["Speak", "Exit"]
        if i > 0:
            ch[0] = "Speak Again"
        
        box = buttonbox("IT'S NOT JUST ABOUT THE HANDS", image=sign_lang_image, choices=ch)
        i += 1
        if box == ch[0]:
            await takeCommandHindi()
        else:
            quit()

asyncio.run(main())
