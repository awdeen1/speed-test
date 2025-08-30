from tkinter import *


def tag_edit(word_location, text_box: Text, tag, **kwargs):
    start, stop = word_location

    if kwargs.get("add") is not None:
        text_box.tag_add(tag, f"1.{sum(start)}", f"1.{sum(stop)}")

    if kwargs.get("remove") is not None:
        text_box.tag_remove(tag, f"1.{sum(start)}", f"1.{sum(stop)}")

class TkTimer:
    def __init__(self, root, callback):
        self.master = root
        self.callback = callback

        self._time_start = 60
        self._time_end = 0

        self.time_display = StringVar()
        self.time_display.set("60 seconds.")

        self.running = True

    def run_timer(self):
        self._time_start-=1
        if self._time_start > self._time_end:
            self.master.after(ms=1000, func=self.run_timer)
            self.time_display.set(f"{self._time_start} seconds.")
        else:
            self.running = False
            self.callback()

class WordHandler:
    def __init__(self, text):
        self.correct_words = []
        self.incorrect_words = []

        self.word_index = 0

        self.text = text.split(" ")

    def check_correct(self, user_input):
        next_word = self.text[self.word_index - 1]

        if next_word == user_input:
            self.correct_words.append(next_word)
            return True

        if next_word != user_input:
            self.incorrect_words.append(next_word)
            return False

        return None

    def get_stats(self):
        wpm = len(self.correct_words)
        cps = round(sum([len(word) for word in self.correct_words])/60, 2)
        return cps, wpm

    def get_word_location(self, location_type=None):
        index_skip = 1 if location_type == "next" else 0

        word_gap = 1
        stop = [len(word) + word_gap for word in self.text[:self.word_index + index_skip]]
        start = stop[:-1]
        return start, stop
