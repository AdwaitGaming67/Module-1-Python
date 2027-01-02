name = input("Enter your real name, Agent: ")
gadget = input("Enter your favorite gadget: ")

agent_number = 7
speed_rating = 9.5
is_active = True

print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("Agent Number:", agent_number, "-> type:", type(agent_number))
print("Speed Rating:", speed_rating, "-> type:", type(speed_rating))
print("Is Active:", is_active, "-> type:", type(is_active))

agent_number_text = str(agent_number)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print("Agent Number as text:", agent_number_text, "-> type:", type(agent_number_text))
print("speed Rating as text:", speed_rating_text, "-> type:", type(speed_rating_text))
print("Status as text:", status_text, "-> type:", type(status_text))

first_three = name[0:3]
last_letter = name[-1:]
code_name  = first_three + last_letter
print("First 3 letters of name:", first_three)
print("Last letter of name:", last_letter)
print("Secret Code Name:", code_name)

reversed_gadget = gadget[::-1]
print("Reversed Gadget Name:", reversed_gadget)