class Father:
    def __init__(self):
        print("Father Constructor")


class Mother:
    def __init__(self):
        print("Mother Constructor")


class Child(Father, Mother):
    pass


c1 = Child()