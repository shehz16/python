totalchores = 4
original_chores = totalchores
print("you have", original_chores, "chores to do.")

completed_count = 0
chores_num = 1

while chores_num <= totalchores:
    if chores_num == 1: next_chore = "make your bed"
    if chores_num == 2: next_chore = "wash the dishes"
    if chores_num == 3: next_chore = "vacuum the living room"
    if chores_num == 4: next_chore = "take out the trash"
    completed = input(f"Have you completed {next_chore}? (yes/no): ").lower()
    if completed == "yes":
        completed_count += 1
        chores_num += 1
    print(f"You have completed {completed_count} out of {totalchores} chores.")

print("All chores completed! Great job!")
print("You have completed", completed_count, "out of", original_chores, "chores.")

test_value = 0
safety_counter = 0
#infinite loop safety check
while test_value < 5:
    test_value += 1
    safety_counter += 1
    if safety_counter > 10:
        print("Safety counter exceeded, breaking the loop.")
        break