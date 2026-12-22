#INSTRUCTOR'S GUIDE
#1: Ask students to write a loop that does the following:
        #asks the user to input how many hours of sleep they get per night as an integer
        #tells them they need to sleep more if they report less than 7 hours
        #tells them they are getting enough sleep if they report 7 or more hours
        #asks the user to input how many hours of sleep they get per night
#2: Ask students to compare their answer with another student
#3: After a few minutes, ask a few students to share their answers
#4: Walk through each of the examples below, explaining the two
    #types of loops and how they can be used for this problem
#5: Ask students which loop they think is better for this scenario
#6: Ask students what the difference between for and while loops
    #is and how to decide which is better 

#MATERIALS LIST
#all students should have a computer with Thonny and Python downloaded
#instructor should be able to project example solutions
#whiteboard so students can present their solutions to the class

#LEARNING GOALS
#practice writing loops
#practice writing different versions of code that do the same thing
#practice identifying the difference between for and while loops
#practice identiffying the optimal type of loop to use in different scenarios

#while loop example
    #this loop is optimal because it allows you to write a third conditional to 
    #check the type of input and repeat the loop if a user doesn't enter an integer
while True:
    num_hours = int(input("how many hours of sleep do you get on average (enter an integer)?: "))
    if num_hours < 7:
        print("you need to sleep more! aim for at least 7 hours a night!")
        break
    elif num_hours >= 7:
        print("you are getting enough sleep! yay!")
        break

#for loop example
    #this loop is not as optimal because it is impossible to check the
    #type of input and repeat the loop if a user doesn't enter an integer
num_hours =  int(input("how many hours of sleep do you get on average?: "))
for i in range (num_hours):
        if num_hours < 7:
            print("you need to sleep more! aim for at least 7 hours a night!")
            break
        if int(num_hours) >= 7:
            print("you are getting enough sleep! yay!")
            break