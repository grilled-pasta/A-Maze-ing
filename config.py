# Coordinate = (int, int)
Coordinate = tuple[int, int]


class Config:
    def __init__(self):
        self.width = 0
        self.height = 0
        self.entry = (0, 0)
        self.exit = (0, 0)
        self.output_file = ""
        self.perfect = True
