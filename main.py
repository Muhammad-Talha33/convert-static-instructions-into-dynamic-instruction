import asyncio
from agents import Runner, set_tracing_disabled, SQLiteSession
from my_agent.hotel_assistant import hotel_assistant
from my_schema.hotel_structure_schema import HotelStructure

set_tracing_disabled(True)

async def main():
    data = HotelStructure(hotel_name="Pearl", total_rooms=200, owner_name="Muhammad Talha", spec_rooms=20, guest_type="leisure", room_pref="luxury")

    session = SQLiteSession("mysession123", "conversations.db")

    while True:
     prompt = input("Enter your query: ")
     print("")
     if prompt == "":
        break
     result = await Runner.run(
        starting_agent=hotel_assistant,
        input=prompt,
        context=data,
        session=session
     )
     print("FINAL OUTPUT:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
