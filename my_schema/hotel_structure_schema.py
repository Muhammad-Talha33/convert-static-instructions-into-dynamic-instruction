from pydantic import BaseModel

class HotelStructure(BaseModel):
    hotel_name:str
    total_rooms:int
    owner_name:str
    spec_rooms:int
    guest_type : str
    room_pref : str