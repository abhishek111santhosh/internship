from playsound import playsound
import time
import os


def alarm(seconds, sound_file="alarm.mp3"):
    time_elapsed = 0

    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed += 1

        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60
        print(f"{minutes_left:02d}:{seconds_left:02d}")

    print("Time is up!")
    if os.path.exists(sound_file):
        playsound(sound_file)
    else:
        print(f"Sound file not found: {sound_file}. Add a valid audio file or update the file path.")


if __name__ == "__main__":
    alarm(10)