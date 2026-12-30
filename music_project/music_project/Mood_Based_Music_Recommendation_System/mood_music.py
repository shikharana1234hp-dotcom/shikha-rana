"""
Mood-Based Music Recommendation System
-------------------------------------
A beginner-friendly Python GUI project using Tkinter.

How to run:
1. Install Python 3.
2. Save this file as mood_music.py
3. Open the folder in VS Code.
4. Run: python mood_music.py

No extra Python packages are required.
Internet is needed only when you click "Play on YouTube".
"""

import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
from urllib.parse import quote_plus

# Each mood contains a short list of song recommendations.
# The app opens a YouTube search for the selected song.
PLAYLISTS = {
    "Happy": [
        ("Happy", "Pharrell Williams"),
        ("Uptown Funk", "Mark Ronson ft. Bruno Mars"),
        ("Can't Stop the Feeling!", "Justin Timberlake"),
        ("Ilahi", "Arijit Singh"),
    ],
    "Sad": [
        ("Channa Mereya", "Arijit Singh"),
        ("Agar Tum Saath Ho", "Alka Yagnik, Arijit Singh"),
        ("Someone Like You", "Adele"),
        ("Let Her Go", "Passenger"),
    ],
    "Relaxed": [
        ("Weightless", "Marconi Union"),
        ("Perfect", "Ed Sheeran"),
        ("Kun Faya Kun", "A.R. Rahman, Javed Ali, Mohit Chauhan"),
        ("Sunset Lover", "Petit Biscuit"),
    ],
    "Energetic": [
        ("Believer", "Imagine Dragons"),
        ("Zinda", "Siddharth Mahadevan"),
        ("Kar Har Maidaan Fateh", "Sukhwinder Singh, Shreya Ghoshal"),
        ("Eye of the Tiger", "Survivor"),
    ],
    "Romantic": [
        ("Perfect", "Ed Sheeran"),
        ("Raataan Lambiyan", "Jubin Nautiyal, Asees Kaur"),
        ("Kesariya", "Arijit Singh"),
        ("All of Me", "John Legend"),
    ],
    "Focused": [
        ("Experience", "Ludovico Einaudi"),
        ("River Flows in You", "Yiruma"),
        ("Time", "Hans Zimmer"),
        ("Nuvole Bianche", "Ludovico Einaudi"),
    ],
}


class MoodMusicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MoodTune - Music Recommendation")
        self.root.geometry("760x570")
        self.root.minsize(650, 500)
        self.root.configure(bg="#17152b")

        self.selected_mood = tk.StringVar(value="Happy")
        self.current_songs = []

        title = tk.Label(
            root, text="🎵 MoodTune", font=("Arial", 27, "bold"),
            bg="#17152b", fg="#e8d9ff"
        )
        title.pack(pady=(18, 3))

        subtitle = tk.Label(
            root, text="Music that matches the way you feel",
            font=("Arial", 11), bg="#17152b", fg="#c5b8df"
        )
        subtitle.pack(pady=(0, 18))

        panel = tk.Frame(root, bg="#262341", padx=18, pady=16)
        panel.pack(fill="x", padx=28)

        tk.Label(
            panel, text="How are you feeling today?",
            font=("Arial", 14, "bold"), bg="#262341", fg="white"
        ).pack(anchor="w", pady=(0, 10))

        mood_box = ttk.Combobox(
            panel, textvariable=self.selected_mood,
            values=list(PLAYLISTS.keys()), state="readonly",
            font=("Arial", 12), width=24
        )
        mood_box.pack(anchor="w")

        recommend_btn = tk.Button(
            panel, text="Get Music Recommendations",
            command=self.recommend, font=("Arial", 11, "bold"),
            bg="#9b72cf", fg="white", activebackground="#8056b8",
            activeforeground="white", relief="flat", padx=16, pady=9,
            cursor="hand2"
        )
        recommend_btn.pack(anchor="w", pady=(14, 0))

        self.result_title = tk.Label(
            root, text="Recommended songs will appear here",
            font=("Arial", 14, "bold"), bg="#17152b", fg="#e8d9ff"
        )
        self.result_title.pack(anchor="w", padx=32, pady=(20, 8))

        self.song_frame = tk.Frame(root, bg="#17152b")
        self.song_frame.pack(fill="both", expand=True, padx=28)

        footer = tk.Label(
            root, text="Choose a song and open its YouTube search to listen.",
            font=("Arial", 9), bg="#17152b", fg="#aaa0c4"
        )
        footer.pack(pady=(4, 14))

        self.recommend()

    def recommend(self):
        mood = self.selected_mood.get()
        self.current_songs = PLAYLISTS.get(mood, [])
        self.result_title.config(text=f"Songs for your {mood.lower()} mood")

        for widget in self.song_frame.winfo_children():
            widget.destroy()

        for number, (song, artist) in enumerate(self.current_songs, start=1):
            row = tk.Frame(self.song_frame, bg="#262341", padx=12, pady=9)
            row.pack(fill="x", pady=5)

            song_text = tk.Label(
                row, text=f"{number}.  {song}\n      {artist}",
                justify="left", anchor="w", font=("Arial", 11),
                bg="#262341", fg="white"
            )
            song_text.pack(side="left", fill="x", expand=True)

            play_btn = tk.Button(
                row, text="Play on YouTube",
                command=lambda s=song, a=artist: self.play_song(s, a),
                bg="#6f55a5", fg="white", activebackground="#584184",
                activeforeground="white", relief="flat",
                font=("Arial", 9, "bold"), padx=10, pady=7,
                cursor="hand2"
            )
            play_btn.pack(side="right", padx=(8, 0))

    @staticmethod
    def play_song(song, artist):
        search_text = quote_plus(f"{song} {artist} official")
        url = f"https://www.youtube.com/results?search_query={search_text}"
        webbrowser.open(url)


if __name__ == "__main__":
    window = tk.Tk()
    app = MoodMusicApp(window)
    window.mainloop()
