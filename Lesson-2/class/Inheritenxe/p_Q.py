class Father:
    def __init__(self):
        print("Father Constructor")


class Son(Father):
    def __init__(self):
        super().__init__()
        print("Son Constructor")


s1 = Son()
