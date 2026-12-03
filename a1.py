# ================================
# SCHOOL CLUB MEMBER BADGE
# ================================

# ---------- PART 1: member details ----------
# YOUR CODE HERE
name = input("Whats your name?:  ")
club = input("Whats your club name?:  ")
# Ask for the member name and the club name with input().
# Save each answer in its own variable.

# ---------- PART 2: data types ----------
# YOUR CODE HERE
member_number = 8
points = 9.5
is_active = True

print(f"\nMember Number!:  {member_number} -> type: {type(member_number)}")
print(f"Points!:  {points} -> type:  {type(points)}")
print(f"Status!:  {is_active} -> type:  {type(is_active)}")
# Make member_number = 8, points = 9.5 and is_active = True.
# Print each one with its data type, using type().

# ---------- PART 3: badge code ----------
# YOUR CODE HERE
badge_code = name[0:3] + club[-1] + str(member_number)
print(f"Badge code!:  {badge_code}")

# Join: the first 3 letters of the name,
#       the last letter of the club,
#       and the member number turned into text.
# Save it in badge_code and print it.

# ---------- PART 4: final badge ----------
print("\n===== CLUB BADGE =====\n")
# YOUR CODE HERE
print("Member!:  " + name)
print("Club!:  " + club)
print("Code!:  " + badge_code)
print("Points!:  " + str(points) + " | Active!:  " + str(is_active))
# Print four lines: Member, Club, Code and Points | Active.
# Join the words and the values with +.
