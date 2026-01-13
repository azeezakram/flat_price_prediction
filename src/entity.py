from enum import Enum
from typing import Literal
from pydantic import BaseModel


class DistrictName(str, Enum):
    Moskovskij = "Moskovskij"
    Nevskij = "Nevskij"
    Kirovskij = "Kirovskij"
    Krasnoselskij = "Krasnoselskij"
    Vyborgskij = "Vyborgskij"
    Centralnyj = "Centralnyj"
    Petrogradskij = "Petrogradskij"


class HouseRequest(BaseModel):
    kitchen_area: float
    bath_area: float
    other_area: float
    extra_area: float
    ceil_height: float
    total_area: float

    extra_area_count: int
    year: int
    floor_max: int
    floor: int
    bath_count: int
    rooms_count: int

    gas: Literal[0, 1]
    hot_water: Literal[0, 1]
    central_heating: Literal[0, 1]

    extra_area_type_name: Literal[0, 1, 2]  # 0=none, 1=balcony, 2=loggia
    district_name: DistrictName


class HouseFeatures(BaseModel):
    kitchen_area: float
    bath_area: float
    other_area: float
    extra_area: float
    ceil_height: float
    total_area: float
    area_per_room: float
    kitchen_room_ratio: float
    floor_ratio: float
    extra_area_count: int
    year: int
    floor_max: int
    floor: int
    bath_count: int
    rooms_count: int
    age: int
    gas: int
    hot_water: int
    central_heating: int
    extra_area_type_name: int
    district_name: str
    has_extra_area: int
    old_house_flag: int
