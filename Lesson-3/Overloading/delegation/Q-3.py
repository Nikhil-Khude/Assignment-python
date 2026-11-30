class camera:
    def take_photo(self):
        print("Photo Captured")

class musicplayer:
    def play_music(self):
        print("Playing Music")

class smartphone:
    def __init__(self):
        self.camera=camera()
        self.music=musicplayer()

    def use_phone(self):
        self.camera.take_photo()
        self.music.play_music()

u=smartphone()
u.use_phone()