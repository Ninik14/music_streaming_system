from songs import PopSong, RockSong, ClassicalSong
from user import User
from streaming_system import StreamingSystem

def main():
    #  სისტემის შექმნა
    system = StreamingSystem("GeorgianMusic Streaming")

    #  სიმღერების დამატება (13 სიმღერა)
    s1 = PopSong("Billie Jean", "Michael Jackson", 219, True)
    s2 = PopSong("Blinding Lights", "The Weekend", 200, True)
    s3 = RockSong("Bohemian Rhapsody", "Queen", 354, 9, True)
    s4 = RockSong("Stairway to Heaven", "Led Zeppelin", 482, 8, True)
    s5 = ClassicalSong("Moonlight Sonata", "Ludwig van Beethoven", 330, "Ludwig van Beethoven", "Romantic", ["Piano"])
    s6 = ClassicalSong("Four Seasons: Spring", "Vivaldi", 200, "Antonio Vivaldi", "Baroque", ["Violin", "Orchestra"])
    s7 = PopSong("Shape of You", "Ed Sheeran", 233, False)
    s8 = RockSong("Hotel California", "Eagles", 390, 7, True)
    s9 = ClassicalSong("Symphony No. 5", "Beethoven", 435, "Ludwig van Beethoven", "Classical", ["Orchestra"])
    s10 = PopSong("Bad Guy", "Billie Eilish", 194, True)
    s11 = RockSong("Sweet Child O' Mine", "Guns N' Roses", 356, 8, True)
    s12 = ClassicalSong("Clair de Lune", "Debussy", 300, "Claude Debussy", "Impressionist", ["Piano"])
    s13 = PopSong("Rolling in the Deep", "Adele", 228, True)

    songs = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
    for song in songs:
        system.add_song(song)

    #  მომხმარებლების რეგისტრაცია
    u1 = User("giorgi_music", "giorgi@gmail.com", False)
    u2 = User("mari_beats", "mari@gmail.com", True, 9.99)
    u3 = User("nino_classic", "nino@gmail.com", False)
    u4 = User("dato_rock", "dato@gmail.com", True, 12.99)
    u5 = User("luka_pop", "luka@gmail.com", False)
    users = [u1, u2, u3, u4, u5]

    for user in users:
        system.add_user(user)

    #  მოსმენები
    u1.listen_to_song(s1, "2025-01-10")
    u1.listen_to_song(s3, "2025-01-10")
    u1.listen_to_song(s3, "2025-01-11")
    u1.listen_to_song(s10, "2025-01-11")

    u2.listen_to_song(s1, "2025-01-11")
    u2.listen_to_song(s2, "2025-01-11")
    u2.listen_to_song(s3, "2025-01-12")
    u2.listen_to_song(s4, "2025-01-12")
    u2.listen_to_song(s11, "2025-01-13")

    u3.listen_to_song(s5, "2025-01-13")
    u3.listen_to_song(s6, "2025-01-13")
    u3.listen_to_song(s9, "2025-01-14")
    u3.listen_to_song(s12, "2025-01-14")

    u4.listen_to_song(s3, "2025-01-14")
    u4.listen_to_song(s4, "2025-01-14")
    u4.listen_to_song(s8, "2025-01-15")
    u4.listen_to_song(s11, "2025-01-15")

    u5.listen_to_song(s1, "2025-01-15")
    u5.listen_to_song(s7, "2025-01-15")
    u5.listen_to_song(s10, "2025-01-16")
    u5.listen_to_song(s13, "2025-01-16")

    #  რეიტინგები
    u1.rate_song(s1, 4.5)
    u1.rate_song(s3, 5.0)
    u1.rate_song(s10, 4.0)

    u2.rate_song(s1, 4.7)
    u2.rate_song(s2, 4.8)
    u2.rate_song(s3, 4.9)
    u2.rate_song(s4, 4.6)
    u2.rate_song(s11, 4.8)

    u3.rate_song(s5, 4.7)
    u3.rate_song(s6, 4.6)
    u3.rate_song(s9, 4.8)
    u3.rate_song(s12, 4.9)

    u4.rate_song(s3, 4.9)
    u4.rate_song(s8, 4.7)
    u4.rate_song(s11, 4.6)

    u5.rate_song(s1, 4.8)
    u5.rate_song(s7, 4.7)
    u5.rate_song(s10, 4.5)
    u5.rate_song(s13, 4.6)

    # 6. პლეილისტები
    u1.create_playlist("My Favorites")
    u1.add_to_playlist("My Favorites", s1)
    u1.add_to_playlist("My Favorites", s3)
    u1.add_to_playlist("My Favorites", s10)

    u2.create_playlist("Workout")
    u2.add_to_playlist("Workout", s3)
    u2.add_to_playlist("Workout", s4)
    u2.add_to_playlist("Workout", s8)
    u2.add_to_playlist("Workout", s11)

    u3.create_playlist("Classic Mood")
    u3.add_to_playlist("Classic Mood", s5)
    u3.add_to_playlist("Classic Mood", s6)
    u3.add_to_playlist("Classic Mood", s9)
    u3.add_to_playlist("Classic Mood", s12)

    u4.create_playlist("Rock Power")
    u4.add_to_playlist("Rock Power", s3)
    u4.add_to_playlist("Rock Power", s4)
    u4.add_to_playlist("Rock Power", s8)
    u4.add_to_playlist("Rock Power", s11)

    u5.create_playlist("Pop Hits")
    u5.add_to_playlist("Pop Hits", s1)
    u5.add_to_playlist("Pop Hits", s7)
    u5.add_to_playlist("Pop Hits", s10)
    u5.add_to_playlist("Pop Hits", s13)

    # კონსოლში სტატისტიკის ბეჭდვა
    print("ყველაზე პოპულარული არტისტი:", system.get_most_popular_artist())
    print("TOP 5 სიმღერა რეიტინგით:")
    for song in system.get_top_rated_songs(5):
        print(f"- {song} {song.get_average_rating():.1f}/5.0")

    print("\nTOP 5 სიმღერა მოსმენებით:")
    for song in system.get_most_played_songs(5):
        print(f"- {song}  {song.play_count} მოსმენა")

    print("\nპრემიუმ შემოსავალი:", f"{system.get_total_premium_revenue():.2f} ლარი")

    #  ანგარიშის გენერაცია
    system.generate_report("streaming_report.txt")
    print("\nანგარიში წარმატებით შეიქმნა: streaming_report.txt")


if __name__ == "__main__":
    main()
