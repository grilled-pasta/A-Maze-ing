from typing import Annotated

from pydantic import BaseModel, Field

# Coordinate = (int, int)
Coordinate = tuple[int, int]

PositiveInt = Annotated[int, Field(gt=0)]


class Config(BaseModel):
    width: PositiveInt
    height: PositiveInt
    entry: tuple[PositiveInt, PositiveInt]
    exit: tuple[PositiveInt, PositiveInt]
    output_file: str = Field()
    # TODO: perfect is a string True or False
    perfect: bool = Field()


# class Config:
#     def __init__(self):
#         self.width = 0
#         self.height = 0
#         self.entry = (0, 0)
#         self.exit = (0, 0)
#         self.output_file = ""
#         self.perfect = True
