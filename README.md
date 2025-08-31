# Convert Static Instructions into Dynamic Instructions  

## 📌 Objective  
The goal of this assignment is to **convert static hotel booking instructions into dynamic ones** using **OpenAI’s Agent SDK**.  
The assistant dynamically responds to user queries by retrieving hotel details (like total rooms, special rooms, guest type, and room preferences) from the context.  

## 🏨 Features  
- Stores hotel details dynamically through context.  
- Suggests different room options depending on **guest type**:  
  - Leisure  
  - Business  
  - Family  
  - Medical  
  - Executive  
  - Student  
- Further customizes suggestions based on **room preference**:  
  - Luxury  
  - Standard  
  - Suite  
  - Basic  
  - Deluxe  
  - Dorm/Shared  
- Provides an interactive booking flow, including:  
  - Check-in / check-out dates.  
  - Number of guests.  
  - Room type preference.  
  - Special requests.  

## Logs / Demonstration

### Figure 1: Booking Flow 
![Log Image](/Logs/Log1.PNG)

> **Description:** In this example, the user starts with a general query about booking a room. The assistant dynamically asks for stay dates, number of guests, and preferences. It then recommends a suitable room and provides availability details.  

### Figure 2: Confirming Reservation 
![Log Image](/Logs/Log2.PNG)

> **Description:** Here, the user provides personal details (name, email, phone) for completing the booking.  The assistant confirms the reservation with all details and offers additional services.  

---

## ✅ Outcome  

- Static hotel booking instructions were **successfully converted into dynamic responses**.  
- The hotel assistant is now able to **store and retrieve multiple details** (hotel info, guest type, room preferences).  
- User queries now result in **context-based, personalized answers** instead of fixed static text.  
- The system provides an **interactive flow** for booking rooms, confirming reservations, and handling special requests.  
