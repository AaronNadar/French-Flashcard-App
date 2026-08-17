import random
from tkinter import *
import pandas
from pandas import read_csv
BACKGROUND_COLOR = "#B1DDC6"
words = {}

try:
    data = read_csv(r"C:\Users\Josephine\Python\PythonProject\day_31\data\words_to_learn.csv")
except FileNotFoundError:
    data = read_csv(r"C:\Users\Josephine\Python\PythonProject\day_31\data\french_words.csv")

word_list = data.to_dict(orient="records")


def french():
    global words, timer
    window.after_cancel(timer)
    words = random.choice(word_list)
    canvas.itemconfig(title, text="French", fill = "black")
    canvas.itemconfig(word, text=words['French'], fill = "black")
    canvas.itemconfig(card, image = front_card)
    timer = window.after(3000,func=change_cards)

def change_cards():
    canvas.itemconfig(card, image= back_card)
    canvas.itemconfig(title, text = "English", fill = "white")
    canvas.itemconfig(word, text= words['English'], fill = "white")

def correct():
    word_list.remove(words)
    df = pandas.DataFrame(word_list)
    df.to_csv(r"C:\Users\Josephine\Python\PythonProject\day_31\data\words_to_learn.csv", index=False)
    french()



window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
timer = window.after(3000, change_cards)
canvas = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
front_card = PhotoImage(file=r"C:\Users\Josephine\Python\PythonProject\day_31\images\card_front.png")
back_card = PhotoImage(file=r"C:\Users\Josephine\Python\PythonProject\day_31\images\card_back.png")

card = canvas.create_image(405, 270, image= front_card)

title = canvas.create_text(400, 150, text="", font=("Ariel", 40, "italic"))
word = canvas.create_text(400, 263, text="", font=("Ariel", 60, "bold"))

canvas.grid(column=0, row=0, columnspan=2)

right_img = PhotoImage(file=r"C:\Users\Josephine\Python\PythonProject\day_31\images\right.png")
right = Button(image=right_img, highlightthickness=0, command=correct)
right.grid(column=1, row=1)

wrong_img = PhotoImage(file=r"C:\Users\Josephine\Python\PythonProject\day_31\images\wrong.png")
wrong = Button(image=wrong_img, highlightthickness=0, command=french)
wrong.grid(column=0, row=1)
french()



window.mainloop()