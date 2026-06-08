import os
import random
import time

try:
    import curses
    from curses import wrapper
    USE_CURSES = True
except ImportError:
    curses = None
    USE_CURSES = False

    def wrapper(func):
        func(None)


def start_screen(stdscr):
    if USE_CURSES:
        stdscr.clear()
        stdscr.addstr("Welcome to the Speed Typing Test!")
        stdscr.addstr("\nPress any key to begin!")
        stdscr.refresh()
        stdscr.getkey()
    else:
        print("Welcome to the Speed Typing Test!")
        input("Press Enter to begin...")

def display_text(stdscr, target, current, wpm=0):
    if USE_CURSES:
        stdscr.addstr(target)
        stdscr.addstr(1, 0, f"WPM: {wpm}")

        for i, char in enumerate(current):
            correct_char = target[i]
            color = curses.color_pair(1)
            if char != correct_char:
                color = curses.color_pair(2)

            stdscr.addstr(0, i, char, color)
    else:
        print("\nType the following text:")
        print(target)
        print(f"WPM: {wpm}\n")

def load_text():
    default_texts = [
        "The quick brown fox jumps over the lazy dog.",
        "Practice makes perfect and persistence pays off.",
        "Typing is a skill that improves with repetition.",
    ]

    if os.path.exists("text.txt"):
        with open("text.txt", "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
        if lines:
            return random.choice(lines)

    return random.choice(default_texts)

def wpm_test(stdscr):
    target_text = load_text()

    if USE_CURSES:
        current_text = []
        wpm = 0
        start_time = time.time()
        stdscr.nodelay(True)

        while True:
            time_elapsed = max(time.time() - start_time, 1)
            wpm = round((len(current_text) / (time_elapsed / 60)) / 5)

            stdscr.clear()
            display_text(stdscr, target_text, current_text, wpm)
            stdscr.refresh()

            if "".join(current_text) == target_text:
                stdscr.nodelay(False)
                break

            try:
                key = stdscr.getkey()
            except Exception:
                continue

            if ord(key) == 27:
                break

            if key in ("KEY_BACKSPACE", '\b', "\x7f"):
                if len(current_text) > 0:
                    current_text.pop()
            elif len(current_text) < len(target_text):
                current_text.append(key)
    else:
        print("\n--- Typing Test ---")
        print("Enter the text exactly as shown and press Enter when finished.")
        print(target_text)
        input("\nPress Enter when you are ready...")

        start_time = time.time()
        typed_text = input("\nStart typing: ")
        elapsed = max(time.time() - start_time, 1)
        wpm = round((len(typed_text) / (elapsed / 60)) / 5)

        print(f"\nTime: {elapsed:.2f}s")
        print(f"WPM: {wpm}")
        print("Correct!" if typed_text == target_text else "Not exact. Keep practicing!")
        input("\nPress Enter to continue...")


def main(stdscr):
    if USE_CURSES:
        curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)

    start_screen(stdscr)
    while True:
        wpm_test(stdscr)
        if USE_CURSES:
            stdscr.addstr(2, 0, "You completed the text! Press any key to continue...")
            key = stdscr.getkey()
            if ord(key) == 27:
                break
        else:
            choice = input("\nType again? (y/n): ").strip().lower()
            if choice != "y":
                break

wrapper(main)