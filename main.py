from game import guess

def menu():

    while True:
       print("------ LET'S PLAY A GAME ------") 
       print("\n 1. Guess the number ")
       print("2. Exit")

       choice = int(input("enter your choice: "))

       if choice == 1:
           guess()
       elif choice == 2:
           print("-----Thank you!! for playing!!----")
           break
       else:
           print("invalid choice .....") 

menu()           
           