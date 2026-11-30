class camera:
    def take_photo(self):
        print("Caputr photo")

class mobile:
    def __init__(self):
        self.camera=camera()

    def click_photo(self):
        self.camera.take_photo()

obj=mobile()
obj.click_photo()