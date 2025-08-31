from agents import Agent
from my_confg.gemini_confg import MODEL
from dynamic_instructions.dynamic_instruction import hotel_instruction

hotel_assistant = Agent(
    name="Hotel Customer Care Assistant",
    instructions=hotel_instruction,
    model=MODEL
)
 