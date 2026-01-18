import numpy as np
from src.entity import HouseRequest, HouseFeatures


def create_features(req: HouseRequest) -> HouseFeatures:
    area_per_room = req.total_area / max(req.rooms_count, 1e-6)
    kitchen_room_ratio = req.kitchen_area / max(req.rooms_count, 1e-6)
    floor_ratio = req.floor / max(req.floor_max, 1e-6)
    old_house_flag = int(req.year < 2000)
    age = 2024 - req.year
    has_extra_area = int(req.extra_area > 0)

    kitchen_area = np.log1p(req.kitchen_area)
    bath_area = np.log1p(req.bath_area)
    other_area = np.log1p(req.other_area)
    extra_area = np.log1p(max(req.extra_area, 0))
    total_area = np.log1p(req.total_area)
    area_per_room_log = np.log1p(area_per_room)

    return HouseFeatures(
        kitchen_area=kitchen_area,
        bath_area=bath_area,
        other_area=other_area,
        extra_area=extra_area,
        ceil_height=req.ceil_height,
        total_area=total_area,
        area_per_room=area_per_room_log,
        kitchen_room_ratio=kitchen_room_ratio,
        floor_ratio=floor_ratio,
        extra_area_count=req.extra_area_count,
        year=req.year,
        floor_max=req.floor_max,
        floor=req.floor,
        bath_count=req.bath_count,
        rooms_count=req.rooms_count,
        age=age,
        gas=req.gas,
        hot_water=req.hot_water,
        central_heating=req.central_heating,
        extra_area_type_name=req.extra_area_type_name,
        district_name=req.district_name.value,
        has_extra_area=has_extra_area,
        old_house_flag=old_house_flag
    )


