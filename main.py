class Word:
    def __init__(self, entered):
        self.entered = entered
    def reverse_string(self):
        print(entered[::-1])

entered = input("Enter a string.")
a = Word(entered)
a.reverse_string()