#Homework Assignment: Conditionals

#LEARNING OUTCOMES
#practice writing conditionals
#practice nesting conditionals
#practice using conditionals within a loop
#practice identifying the difference betwteen if, elif, and else

#STUDENT INSTRUCTIONS:
#write two functions that help users decide what wear based on the weather
#the first function should use a loop and conditionals to ask the user for a temperature
#input in celcius, and then determine whether it is cold, chilly, warm or hot
#The program should then tell the user what to wear based on the weather
    
#EXAMPLE SOLUTION
#write docstring here
def weather():
    while True:
        temp = int(input("what is the temperature celcius?: "))
        if temp <  7:
            return ("cold")
        elif 7 < temp < 15:
            return ("chilly")
        elif 15 < temp < 20:
            return ("warm")
        else:
            return ("hot")

#write docstring here 
def getting_dressed(weather):
    if "cold":
        print("bundle up! make sure to wear a warm jacket, boots, and a hat")
    elif "chilly":
        print("wear a lightweight jacket")
    elif "warm":
        print("no need for a jacket!")
    elif "hot":
        print("wear lightweight clothes and bring a waterbottle!")
        
#write docstring here
def main():
    weather()
    getting_dressed(weather)
    
if __name__ == '__main__':
    main()

    
    

    
        
        