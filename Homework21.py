hab_info = ("Reading", True, 7, 20.5)
print(hab_info)
weekly_hab = (1, 0, 1, 1, 0, 1, 1)
print(weekly_hab)
print("Total days tracked:", len(weekly_hab))
print("Day 1 status:", weekly_hab[0])
print("Day 4 status:", weekly_hab[3])
first_three_days = weekly_hab[0:3]
print("First three days:", first_three_days)
weekend_days = weekly_hab[5:7]
print("Weekend days:", weekend_days)
weekly_habits = weekly_hab + (1,)
print("After adding one more day:", weekly_habits)
completed = weekly_habits.count(1)
missed = weekly_habits.count(0)
print("Completed days:", completed)
print("Missed days:", missed)
done = 0
not_done = 0
for i in range(0, len(weekly_hab)):
    if weekly_hab[i] == 1:
        done += 1
    else:
        not_done += 1
if done > not_done:
    print("Great habit progress!")
else:
    print("Try to be more consistent!")
print("")
print("===== WEEKLY HABIT TRACKER =====")
print("Habit Name:", hab_info[0])
print("Weekly Record:", weekly_hab)
print("Completed:", done)
print("Missed:", not_done)
print("================================")