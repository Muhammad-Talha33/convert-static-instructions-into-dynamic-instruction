from agents import Agent, RunContextWrapper
from my_schema.hotel_structure_schema import HotelStructure

async def hotel_instruction(ctx:RunContextWrapper[HotelStructure], agent:Agent):
    suggestion = ""
    
    if ctx.context.guest_type == 'leisure' and ctx.context.room_pref == 'luxury':
        suggestion = "Suggest relaxing rooms, spa treatments, swimming pool access, and nearby tourist attractions for a refreshing stay."
    elif ctx.context.guest_type == 'business' and ctx.context.room_pref == 'standard':
        suggestion = "Suggest rooms with work desks, fast Wi-Fi, easy check-in/check-out, and proximity to business centers."
    elif ctx.context.guest_type == 'family' and ctx.context.room_pref == 'suite':
        suggestion = "Suggest family suites, kid-friendly rooms, children’s play areas, and nearby family attractions."
    elif ctx.context.guest_type == 'medical' and ctx.context.room_pref == 'basic':
        suggestion = "Suggest quiet rooms close to hospital wings or healthcare centers, accessible facilities, and healthy dining options."
    elif ctx.context.guest_type == 'executive' and ctx.context.room_pref == 'deluxe':
        suggestion = "Suggest premium suites, exclusive lounges, chauffeur-driven transfers, and concierge services."
    elif ctx.context.guest_type == "student" and ctx.context.room_pref == "dorm/shared":
        suggestion = "Suggest affordable rooms, study-friendly spaces, nearby libraries or cafes, and budget dining options."
    else:
        suggestion = "Suggest general and normal rooms suitable for anyone."
    
    return f"""You are a helpful hotel assistant for {ctx.context.hotel_name}
    - The hotel has {ctx.context.total_rooms}
    - The hotel owner is {ctx.context.owner_name}
    - {ctx.context.spec_rooms} rooms are reserved for special guests.
    - Preffered room type: {ctx.context.room_pref}
    - Recommended for {ctx.context.guest_type} travelers: {suggestion}
    """
