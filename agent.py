name = input("Enter your real name, Agent:  ")
gadget = input("Enter your favourite gadget:  ")

agent_number = 27
speed_rating = 3.2
mission_count = 4
height_m = 1.65
is_active = True

print(f"\nName: {name} -> type: {type(name)}")
print(f"Gadget: {gadget} -> type: {type(gadget)}")
print(f"Agent Number: {agent_number} -> type: {type(agent_number)}")
print(f"Speed Rating: {speed_rating} -> type: {type(speed_rating)}")
print(f"Mission Count: {mission_count} -> type: {type(mission_count)}")
print(f"Height (m): {height_m} -> type: {type(height_m)}")
print(f"Is Active: {is_active} -> type: {type(is_active)}\n")

agent_number_text = str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print(f"Agent Number as text: {agent_number_text} -> type: {type(agent_number_text)}")
print(f"Speed Rating as text: {speed_rating_text} -> type: {type(speed_rating_text)}")
print(f"Mission Count as text: {mission_count_text} -> type: {type(mission_count_text)}")
print(f"Status as text: {status_text} -> type: {type(status_text)}\n")

first_two = name[0:2]
last_letter = name[-1:]
code_name = first_two + last_letter
print("\nFirst 2 Letters of Name:", first_two)
print("Last Letter of Name:", last_letter)
print("Secret Code Name:", code_name)

reversed_gadget = gadget[::-1]
print("\nReversed Gadget Name", reversed_gadget)

badge_line_1 = "AGENT " + code_name.upper()
badge_line_2 = "ID " + agent_number_text + " | MISSIONS: " + mission_count_text
badge_line_3 = "SPEED: " + speed_rating_text + " | ACTIVE: " + status_text
badge_line_4 = "SECRET GADGET CODE: " + reversed_gadget.upper()

print("\n")
print("===== SECRET AGENT BADGE =====")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("===============================")