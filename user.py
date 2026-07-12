from songs import Song
from datetime import datetime


class User:
    _user_counter = 0

    def __init__(self, username: str, email: str, is_premium: bool, monthly_fee: float = 0.0):
        # ID-ის გენერაცია
        User._user_counter += 1
        self.user_id = f"U{User._user_counter:03d}"

        self.username = username
        self.email = email
        self.is_premium = is_premium
        self.monthly_fee = monthly_fee

        # მოსმენების ისტორია: [(song_id, time, date)]
        self.listening_history = []

        # პლეილისტები: {playlist_name: [song_id1, song_id2, ...]}
        self.playlists = {}

    def upgrade_to_premium(self, monthly_fee: float) -> None:
        self.is_premium = True
        self.monthly_fee = monthly_fee

    def listen_to_song(self, song: Song, date: str) -> None:
        time_str = datetime.now().strftime("%H:%M:%S")
        self.listening_history.append((song.song_id, time_str, date))
        song.play()

    def rate_song(self, song: Song, rating: float) -> None:
            song.add_rating(rating)

    def create_playlist(self, playlist_name:str ) -> None:
        self.playlists.setdefault(playlist_name, [])

    #{playlist_name: [song_id1, song_id2, ...]}
    def add_to_playlist(self, playlist_name: str, song: Song) -> bool:
        if playlist_name in self.playlists:
            self.playlists[playlist_name].append(song.song_id)
            return True
        return False

    #songs_dict - {song_id: Song ობიექტი}
    def get_playlist_duration(self, playlist_name: str, songs_dict:dict) -> int:
        if playlist_name not in self.playlists:
            return 0

        duration = 0
        for song in self.playlists[playlist_name]:
            if song in songs_dict:
                duration += songs_dict[song].duration
        return duration

    # მოსმენების ისტორია: [(song_id, time, date)]
    # str ინფორმაცია უნდა დავაბრუნოთ ცხრილის ფორმატში
    def get_listening_history(self)-> str:
        if not self.listening_history:
            return "მოსმენების ისტორია ცარიელია."

        result = "Song ID | Time | Date\n"
        result += "-" * 25 + "\n"

        for song in self.listening_history:
            result += f"{song[0]} | {song[1]} | {song[2]}\n"

        return result

    #songs_dict - {song_id: Song ობიექტი}
    def get_total_listening_time(self, song_dict: dict) -> int:
        listening_time = 0
        for song in self.listening_history:
            if song[0] in song_dict:
                listening_time +=song_dict[song[0]].duration
        return listening_time

    #songs_dict - {song_id: Song ობიექტი}
    def get_favorite_artist(self, song_dict: dict) -> str:
        favourite_artist = {}
        for song in self.listening_history:
            if song[0] in song_dict:
                artist = song_dict[song[0]].artist
                favourite_artist[artist] = favourite_artist.get(artist, 0) + 1


        if not favourite_artist:
            return "unknown"

        favourite=max(favourite_artist.values())
        for artist, value in favourite_artist.items():
            if value == favourite:
                return artist

    def __str__(self)->str:
        return f"User: {self.username} (ID: {self.user_id}) - {'Premium' if self.is_premium else 'Free'}"

















