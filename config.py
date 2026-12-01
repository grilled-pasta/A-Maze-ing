from typing import Annotated

from pydantic import BaseModel, Field

PositiveInt = Annotated[int, Field(ge=0)]


class Config(BaseModel):
    width: PositiveInt
    height: PositiveInt
    entry: tuple[PositiveInt, PositiveInt]
    exit: tuple[PositiveInt, PositiveInt]
    output_file: str = Field()
    # TODO: perfect is a string True or False
    perfect: bool = Field()

    @classmethod
    def minimal(
        cls, width: int, height: int, perfect: bool = False
    ) -> "Config":
        return Config(
            width=width,
            height=height,
            entry=(0, 0),
            exit=(width - 1, height - 1),
            output_file="",
            perfect=perfect,
        )
