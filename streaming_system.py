from songs import Song,PopSong,RockSong,ClassicalSong
from user import User
from datetime import datetime

class StreamingSystem:
    def __init__(self, platform_name: str):
        self.platform_name = platform_name

        #სიმღერების ისტორია {song_id: Song ობიექტი}
        self.songs ={}
        #მომხმარებლები {user_id: User ობიექტი}
        self.users ={}

    def add_song(self, song: Song)->None:
        self.songs[song.song_id] = song

    def add_user(self, user: User)->None:
        self.users[user.user_id] = user

    def find_song(self, song_id: str) -> Song | None:
        return self.songs.get(song_id, None)

    def find_user(self, user_id: str) -> User | None:
        return self.users.get(user_id, None)

    def get_songs_by_genre(self, genre: str) -> list:
        if genre not in ["PopSong", "RockSong", "ClassicalSong"]:
            return []

        result = []
        # isinstance(song, PopSong) - ეს სიმღერა პოპ ჟანრისაა?
        # songs ლისტის თითოეული ელემენტი ან PopSong and RockSong ან რომელიმე სხვა ჟანრისააა, ამიტომ მაგას ვამოწმებთ,ემთხვევა თუ არა მოცემულს.
        for song in self.songs.values():
            if genre == "PopSong" and isinstance(song, PopSong):
                result.append(song)
            elif genre == "RockSong" and isinstance(song, RockSong):
                result.append(song)
            elif genre == "ClassicalSong" and isinstance(song, ClassicalSong):
                result.append(song)

        return result

    #list - საუკეთესო სიმღერების დალაგებული სია
    def get_top_rated_songs(self, limit: int = 10) -> list:
        rated_songs = []
        for song in self.songs.values():

            # rated_songs ში დავამატოთ ტუპლები
            rated_songs.append((song.get_average_rating(), song))

        if not rated_songs:
            return []

        #დავსორტოთ რეიტინგის მიხედვით
        sorted_rated_songs = sorted(rated_songs, key=lambda x: x[0], reverse=True)

        top_songs=[]
        for rating,song in sorted_rated_songs[:limit]:
            top_songs.append(song)
        return top_songs

    # list - დალაგებული სია play_count-ის მიხედვით
    def get_most_played_songs(self, limit: int = 10) -> list:
        most_played_songs = []
        for song in self.songs.values():
            most_played_songs.append((song.play_count, song))

        sorted_most_played_songs = sorted(most_played_songs, key=lambda x: x[0], reverse=True)

        top_songs=[]
        for count, song in sorted_most_played_songs[:limit]:
            top_songs.append(song)
        return top_songs

    #ფაილში ჩაწერისას გამოგვადგება
    def get_top_listening_users(self, limit: int = 5) -> list:

        user_times = []

        for user in self.users.values():
            total_seconds = user.get_total_listening_time(self.songs)
            user_times.append((total_seconds, user))

        # დავალაგოთ მოსმენილ დროზე კლებადი თანმიმდევრობით
        sorted_user_times = sorted(user_times, key=lambda x: x[0], reverse=True)

        top_users = []
        for seconds, user in sorted_user_times[:limit]:
            top_users.append((seconds, user))

        return top_users

    def get_total_premium_revenue(self) -> float:
        total_premium = 0.0
        for user in self.users.values():
            if user.is_premium:
                total_premium += user.monthly_fee
        return total_premium

    #ვამოწმებთ,მომხმარებლის მოსმენილი სიმღერა სისტემაში არსებულ სიმღერას ემთხვევა თუ არა და ამ სიმღერის არტისტის საფუძველზე ვითვლით პოპულარულ არტისტს.

    def get_most_popular_artist(self) -> str:
        most_popular_artist = {}
        for user in self.users.values():
            for song_id, time, date in user.listening_history:
                if song_id in self.songs:
                    most_popular_artist[self.songs[song_id].artist]= most_popular_artist.get(self.songs[song_id].artist, 0) + 1

        if not most_popular_artist:
            return "No listening data available"

        mx=max(most_popular_artist.values())

        for name, amount in most_popular_artist.items():
            if amount == mx:
                return name


    def generate_report(self, filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("═══════════════════════════════════════════════\n")
            file.write(f"      {self.platform_name} - ანგარიში\n")
            file.write("═══════════════════════════════════════════════\n\n")

            today = datetime.now().strftime('%Y-%m-%d')
            file.write(f"თარიღი: {today}\n\n")

            file.write("სიმღერების სტატისტიკა\n")
            file.write("-----------------\n")
            file.write(f"ჯამური სიმღერები:{len(self.songs)}\n")
            pop_count = rock_count = classical_count = 0

            for song in self.songs.values():
                if isinstance(song, PopSong):
                    pop_count += 1
                elif isinstance(song, RockSong):
                    rock_count += 1
                elif isinstance(song, ClassicalSong):
                    classical_count += 1

            file.write(f"  - პოპ: {pop_count}\n")
            file.write(f"  - როკ: {rock_count}\n")
            file.write(f"  - კლასიკური: {classical_count}\n\n")

            file.write("ᲛᲝᲛᲮᲛᲐᲠᲔᲑᲚᲔᲑᲘᲡ ᲡᲢᲐᲢᲘᲡᲢᲘᲙᲐ:\n")
            file.write("---------------------------\n")

            premium = 0
            free = 0

            for user in self.users.values():
                if user.is_premium:
                    premium += 1
                else:
                    free += 1

            file.write(f"რეგისტრირებული მომხმარებლები: {len(self.users)}\n")
            file.write(f"  - პრემიუმ აბონენტები: {premium}\n")
            file.write(f"  - უფასო მომხმარებლები: {free}\n\n")

            file.write("ᲤᲘᲜᲐᲜᲡᲣᲠᲘ ᲐᲜᲒᲐᲠᲘᲨᲘ:\n")
            file.write("-------------------\n")

            revenue = self.get_total_premium_revenue()
            popular_artist = self.get_most_popular_artist()

            file.write(f"ყოველთვიური შემოსავალი პრემიუმებიდან: {revenue:.2f} ლარი\n")
            file.write(f"ყველაზე პოპულარული არტისტი: {popular_artist}\n\n")

            file.write("TOP 10 ᲡᲘᲛᲦᲔრა (რეიტინგით):\n")
            file.write("-----------------------------\n")

            top_rated = self.get_top_rated_songs() #list

            #ვწერტ ამ ფორმატში 1. Bohemian Rhapsody - Queen  4.9/5.0 (320 რეიტინგი)
            for i, song in enumerate(top_rated, 1):
                file.write(
                    f"{i}. {song.title} - {song.artist}  "
                    f"{song.get_average_rating():.1f}/5.0 "
                    f"({song.rating_count} რეიტინგი)\n"
                )

            file.write("\n")


            file.write("TOP 10 ᲡᲘᲛᲦᲔᲠᲘ (მოსმენებით):\n")
            file.write("------------------------------\n")

            top_played = self.get_most_played_songs() #list

            # ვწერთ ამ ფორმატში 1. Billie Jean - Michael Jackson  2,450 მოსმენა
            for i, song in enumerate(top_played, 1):
                file.write(
                    f"{i}. {song.title} - {song.artist}  "
                    f"{song.play_count:,} მოსმენა\n"
                )

            file.write("\n")

            file.write("TOP 5 ᲛᲝᲛᲮᲛᲐᲠᲔᲑᲔᲚᲘ (მოსმენილი დრო):\n")
            file.write("------------------------------------\n")

            #მომხმარებლების მოსმენილი დროის დათვლა
            user_times =self.get_top_listening_users()

            for i, (seconds, user) in enumerate(user_times, 1):
                hours = seconds / 3600
                status = "Premium" if user.is_premium else "Free"
                file.write(f"{i}. {user.username} - {hours:.1f} საათი ({status})\n")

            file.write("\n")


            file.write("ᲓᲔᲢᲐᲚᲣᲠᲘ ᲡᲢᲐᲢᲘᲡᲢᲘᲙᲐ ᲟᲐᲜᲠᲔᲑᲘᲡ ᲛᲘᲮᲔᲓᲕᲘᲗ:\n")
            file.write("-----------------------------------------\n\n")

            #                   POP მუსიკა

            file.write("POP ᲛᲣᲡᲘᲙᲐ (PopSong):\n")
            pop_songs = self.get_songs_by_genre("PopSong")
            file.write(f"   ჯამური სიმღერები: {len(pop_songs)}\n\n")

            file.write("   სიმღერების სია:\n")

            total_pop_plays = 0
            total_pop_rating = 0
            pop_rating_count = 0
            chart_toppers = 0

            for song in pop_songs:

                total_pop_plays += song.play_count
                total_pop_rating += song.total_rating
                pop_rating_count += song.rating_count

                if song.is_chart_topper:
                    chart_toppers += 1
                    topper_text = "Chart Topper"
                else:
                    topper_text = ""

                file.write(
                    f"   • {song.song_id} - {song.title} - {song.artist} ({song.get_duration_formatted()}) {topper_text}\n"
                )
                file.write(
                    f"     მოსმენები: {song.play_count:,} | "
                    f"რეიტინგი: {song.get_average_rating():.1f}/5.0\n"
                )

                avg_pop_rating = (total_pop_rating / pop_rating_count) if pop_rating_count else 0

                file.write(f"\n   ჯამური მოსმენები: {total_pop_plays:,}\n")
                file.write(f"   საშუალო რეიტინგი: {avg_pop_rating:.1f}/5.0\n")
                file.write(f"   Chart Toppers: {chart_toppers}\n\n")


            #                   როკ მუსიკა


            file.write(" როკ ᲛᲣᲡᲘᲙᲐ (RockSong):\n")

            rock_songs =  self.get_songs_by_genre("RockSong")
            file.write(f"   ჯამური სიმღერები: {len(rock_songs)}\n\n")
            file.write("   სიმღერების სია:\n")

            total_rock_plays = 0
            total_rock_rating = 0
            rock_rating_count = 0
            total_intensity = 0
            guitar_solos = 0

            for song in rock_songs:
                total_rock_plays += song.play_count
                total_rock_rating += song.total_rating
                rock_rating_count += song.rating_count
                total_intensity += song.intensity_level
                if song.has_guitar_solo:
                    guitar_solos += 1

                file.write(
                    f"   • {song.song_id} - {song.title} - {song.artist} "
                    f"({song.get_duration_formatted()}) "
                    f"Intensity: {song.intensity_level}/10 | "
                    f"Solo: {'✓' if song.has_guitar_solo else '✗'}\n"
                )
                file.write(
                    f"     მოსმენები: {song.play_count:,} | "
                    f"რეიტინგი: {song.get_average_rating():.1f}/5.0\n"
                )

            avg_rock_rating = (total_rock_rating / rock_rating_count) if rock_rating_count else 0
            avg_intensity = (total_intensity / len(rock_songs)) if rock_songs else 0

            file.write(f"\n   ჯამური მოსმენები: {total_rock_plays:,}\n")
            file.write(f"   საშუალო რეიტინგი: {avg_rock_rating:.1f}/5.0\n")
            file.write(f"   საშუალო ინტენსივობა: {avg_intensity:.1f}/10\n")
            file.write(f"   Guitar Solos: {guitar_solos}\n\n")


            #      კლასიკური მუსიკა

            file.write("ᲙᲚᲐᲡᲘᲙᲣᲠᲘ ᲛᲣᲡᲘᲙᲐ (ClassicalSong):\n")

            classical_songs = self.get_songs_by_genre("ClassicalSong")
            file.write(f"   ჯამური სიმღერები: {len(classical_songs)}\n\n")
            file.write("   სიმღერების სია:\n")

            total_classical_plays = 0
            total_classical_rating = 0
            classical_rating_count = 0
            era_count = {} # დიქტი შევქმენი, რადგან შემდეგ ჩამონათვალი უნდა გამოვიტანო - Baroque: 12 სიმღერა ამ სახით

            for song in classical_songs:
                total_classical_plays += song.play_count
                total_classical_rating += song.total_rating
                classical_rating_count += song.rating_count
                era_count[song.era] = era_count.get(song.era, 0) + 1

                instruments = ", ".join(song.instruments) # Instruments: Violin, Orchestra
                file.write(
                    f"   • {song.song_id} - {song.title} - {song.artist} "
                    f"({song.get_duration_formatted()})\n"
                )
                file.write(
                    f"     Era: {song.era} | Instruments: {instruments}\n"
                )
                file.write(
                    f"     მოსმენები: {song.play_count:,} | "
                    f"რეიტინგი: {song.get_average_rating():.1f}/5.0\n"
                )

            avg_classical_rating = (total_classical_rating / classical_rating_count) if classical_rating_count else 0

            file.write(f"\n   ჯამური მოსმენები: {total_classical_plays:,}\n")
            file.write(f"   საშუალო რეიტინგი: {avg_classical_rating:.1f}/5.0\n")
            file.write("   ეპოქების განაწილება:\n")

            for era, count in era_count.items():
                file.write(f"     - {era}: {count} სიმღერა\n")

            file.write("\n")


            file.write("═══════════════════════════════════════════════\n")
            file.write("              ანგარიშის დასასრული\n")
            file.write("═══════════════════════════════════════════════\n")



























