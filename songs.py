class Song:
    _song_counter = 0

    def __init__(self, title: str, artist: str, duration: int):
        # ID-ის გენერაცია
        Song._song_counter += 1
        self.song_id = f"S{Song._song_counter:03d}"

        self.title = title
        self.artist = artist
        self.duration = duration

        self.play_count = 0
        self.total_rating = 0.0
        self.rating_count = 0

    def play(self) -> None:
        self.play_count += 1

    def add_rating(self, rating: float)-> None:
        if 1.0 <= rating <= 5.0:
            self.total_rating += rating
            self.rating_count += 1
        else:
            raise ValueError("Rating must be between 1.0 and 5.0")

    def get_average_rating(self)-> float:
        if self.rating_count == 0:
            return 0.0
        return round(self.total_rating / self.rating_count, 2)

    def get_duration_formatted(self)-> str:
        minutes=self.duration // 60
        seconds=self.duration % 60
        return f"{minutes}:{seconds:02d}"

    def get_info(self)-> str:
        return f"{self.title},{self.artist},{self.duration},{self.total_rating},{self.play_count}"

    def __str__(self)-> str:
        return f"{self.title} - {self.artist}"

class PopSong(Song):
    _pop_counter = 0

    def __init__(self, title: str, artist: str, duration: int , is_chart_topper: bool):
        super().__init__(title,artist,duration)

        PopSong._pop_counter += 1
        self.song_id = f"P{PopSong._pop_counter:03d}"

        self.is_chart_topper = is_chart_topper

    def calculate_popularity_score(self)-> float:
        score = self.play_count * 1.5
        if self.is_chart_topper:
            score += 50
        return score

    def get_chart_status(self)-> str:
        return "Chart Topper" if self.is_chart_topper else "Popular Track"

class RockSong(Song):
    _rock_counter = 0
    def __init__(self, title: str, artist: str, duration: int , intensity_level: int, has_guitar_solo: bool):
        super().__init__(title, artist, duration)

        RockSong._rock_counter += 1
        self.song_id = f"R{RockSong._rock_counter:03d}"

        self.intensity_level = intensity_level
        self.has_guitar_solo = has_guitar_solo

    def calculate_energy_score(self)-> float:
        score= self.intensity_level * 10
        if self.has_guitar_solo:
            score += 25
        return score

    def get_intensity_description(self) -> str:
        if self.intensity_level >= 8:
            level_text = "High Intensity"
        elif self.intensity_level >= 4:
            level_text = "Medium Intensity"
        else:
            level_text = "Low Intensity"

        solo = "Yes" if self.has_guitar_solo else "No"
        return f"{level_text} ({self.intensity_level}/10) | Guitar Solo: {solo}"

class ClassicalSong(Song):
    _classical_counter = 0
    def __init__(self, title: str, artist: str, duration: int, composer: str, era: str, instruments: list):
        super().__init__(title, artist, duration)

        ClassicalSong._classical_counter += 1
        self.song_id = f"C{ClassicalSong._classical_counter:03d}"

        self.composer = composer
        self.era = era
        self.instruments = instruments

    def calculate_complexity_score(self)-> float:
        return (self.duration / 60) * 5 + len(self.instruments) * 10

    def get_classical_info(self)-> str:
        return f"Composer: {self.composer} | Era: {self.era} | Instruments: {self.instruments}"









