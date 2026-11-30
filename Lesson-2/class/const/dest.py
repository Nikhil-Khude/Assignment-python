class cons:
    def __init__(self):
        print("Constructor Created")

    def __del__(self):
        print("constructor Deleted")
s1=cons()
del s1