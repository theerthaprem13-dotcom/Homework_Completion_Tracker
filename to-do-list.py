#Homework Completion Tracker
#Set the number of tasks
total_homework=4
original_count=total_homework

print(f"You have {original_count} tasks to do today!!\n")

#Counter and task number
completed_task=0
task_num=1

#Make the loop

while task_num<=total_homework:
    if task_num==1:
        next_task="Math Worksheet"
    elif task_num==2:
        next_task="Science project"
    elif task_num==3:
        next_task="English writing"
    elif task_num==4:
        next_task="History reading"
    answer=input(f"Have u finished {next_task} yet?(yes/no):")

    if answer=="yes":
        print("Homework task completed")
        completed_task+=1
        task_num+=1
    else:
        print("Okay,finish it and come back!!")
    
    print("Homework tasks remaining:",total_homework-completed_task)

#Homework copleted
print("------------All homework completed!!-------------")
print("Great job finishing all your homework today!!\n")

# infinite loop 
print("Now let's take peek at an infinite loop...")
test_value = 0
safety_counter = 0
 
while test_value <= 0:
    print("This condition never changes, so it would run forever!")
    safety_counter += 1
 
    if safety_counter == 3:
        print("(Stopping here on purpose - a real infinite loop never stops on its own)")
        break
 
# PART 9: Print the final homework checklist summary
print("\n----------HOMEWORK COMPLETION SUMMARY---------------")
print("Homework Assigned Today:", original_count)
print("Homework Completed:", completed_task)
print("Homework Remaining:", total_homework - completed_task)
print("--------------------------------------------------------")

