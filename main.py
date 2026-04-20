class MusicPlayer:
    def __init__(self, song):
        self.song = song

    def play(self):
        print(f"{self.song} chalinyapti")

    def stop(self):
        print("To‘xtatildi")


class Fan:
    def __init__(self, speed):
        self.speed = speed

    def increase(self):
        print("Tezlik oshdi")

    def decrease(self):
        print("Tezlik kamaydi")
