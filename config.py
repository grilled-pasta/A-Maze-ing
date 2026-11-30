from typing import Annotated

from pydantic import BaseModel, Field

Coordinate = tuple[int, int]

PositiveInt = Annotated[int, Field(ge=0)]


class Config(BaseModel):
    width: PositiveInt
    height: PositiveInt
    entry: tuple[PositiveInt, PositiveInt]
    exit: tuple[PositiveInt, PositiveInt]
    output_file: str = Field()
    # TODO: perfect is a string True or False
    perfect: bool = Field()
