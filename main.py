import random
from tkinter import *
from tkinter import messagebox

import words
from logic import WordHandler, tag_edit, TkTimer

root = Tk()
root.geometry("725x400")
root.resizable(width=False, height=False)

text_string = " ".join([random.choice(words.words) for _ in range(200)])

def display_wpm_box():
    cps, wpm = word_h.get_stats()
    messagebox.showinfo(message=f"CPS: {cps} \n WPM: {wpm}")

def start_timer():
    input_box.grab_set()
    timer.run_timer()

word_h = WordHandler(text=text_string)
timer = TkTimer(root=root, callback=display_wpm_box)

def on_submit(event):
    if timer.running:
        word_h.word_index += 1

        current_word = word_h.get_word_location(location_type="current")
        next_word = word_h.get_word_location(location_type="next")

        tag_edit(next_word, text_box=text_box, tag="selected", add=True)

        new_word = user_input.get().strip(" ")
        user_input.set("")

        if word_h.check_correct(new_word):
            tag_edit(current_word, text_box=text_box, tag="selected", remove=True)
            tag_edit(current_word, text_box=text_box, tag="correct", add=True)
        else:
            tag_edit(current_word, text_box=text_box, tag="selected", remove=True)
            tag_edit(current_word, text_box=text_box, tag="incorrect", add=True)

    if word_h.word_index == len(word_h.text):
        display_wpm_box()



timer_label = Label(textvariable=timer.time_display, font=("ariel", 20))
timer_label.grid(row=0, column=1)

text_box = Text(font=("ariel", 15), width=70, height=12, pady=10, padx=10, wrap="word")
text_box.grid(row=1, column=1)
text_box.insert(END, text_string)

text_box.tag_configure("correct", foreground="green")
text_box.tag_configure("incorrect", foreground="red")
text_box.tag_configure("selected", background="grey")

user_input = StringVar()
input_box = Entry(textvariable=user_input)
input_box.grid(row=2, column=1, pady=20)
input_box.bind("<space>", on_submit)


start_button = Button(text="Start Test", command=start_timer, foreground="green")
start_button.grid(row=3, column=1)
start_button.grab_set()


root.mainloop()


