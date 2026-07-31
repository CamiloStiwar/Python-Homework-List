# Camilo Rendon
# 03/11/26
# Fun game that prompts user for data to populate a list and then does fun things with the data
def main():
    #Create an empty list to store the answers in
    foods = []
    #Declare a constant that stores your answer to the question (just 1 answer), and one to store the number of items to be entered (5)
    my_Food = "pizza"
    number_Items = 5
    #Declare and initialize a variable for play again
    play_Again = "yes"
    #Display a friendly attractive Title
    print("=" * 40)
    print("LET'S PLAY SOMETHING FUNNY")
    print("=" * 40)
    #Display a short intro to the game and any rules they should know
    print("Welcome to this game!")
    print("You will enter 5 of your favorite foods!")
    print("Then we will do some funny things with your list!\n")
    #For every time the user said yes they do want to play again do the following:

    while play_Again == "yes":
   
    #Ask the user a question 5 times and add their answer from each time to a list

        foods = []
        for i in range(number_Items):
            food = input("Enter one of your favorite foods: ")
            foods.append(food)
    #Display your answer to the question - using the constant in the output
        print(f"\nMy favorite food is {my_Food}!") 
       
    #If your answer is also in the list display something like "I see we might know the same person as you wrote 'Your Answer' also!" (or whatever your question was about if not a name)
        if my_Food in foods:
            print(f"I see, we bouth like {my_Food}, such a coincidence!") 
    #Otherwise display something like "I see that you don't have a favorite person named 'Your Answer', let's add that name to our list" - and Add the name to the end of the list (or whatever your question was about if not a name)
        else:
            print(f"I see, you don't like {my_Food}, but anyways, let's add that to our list!")
            foods.append(my_Food)
    #Display "Now let's do some fun things with our list of (whatever the list is of):"
        print("\nNow let's do some fun things with our list of food!")
    #Sort the list in ascending order using the sort method
        foods.sort()
    #Display "Here is the list in alphabetical order 'list' "
        print("\nHere is the list in alphabetical order: ", foods)
       
    #Display "The last item in the list now is 'display last item in list' " using -1
        print("\nThe last item in the list now is: ", foods[-1])
       
    #Display "I can count how many items are in the list. There are 'num items in list'  items in the list" (using len)
        print("\nI can count how many items are in the list. There are ", len(foods), "items")
              
       
    #Use an infinite loop (while True) to ask the user to enter an item to be removed from the list.
        while True:
            remove_Item = input("\nEnter a food to remove to the list: ")
            
    #if the item the user enters is in the list delete it and exit the loop (use break)
            if remove_Item in foods:
                foods.remove(remove_Item)
                break
            
    #if the item is not in the list display "Sorry, that item is not in the list, please try again" and keep asking for an item in the list
            else:
                print("Sorry that food is not in the list, try again!")
       
    #Display the number of items in the list now with a friendly sentence
        print("\nNow we have", len(foods), "items on the list!")
    #Loop through the list and display each item on its own line
        print("This is the food that we have in the list right now!")
        for item in foods:
                print(item)
   
    #Use 1 additional method we learned (not already used) or slicing to display something fun to the user
        print("\nJust for fun, here are the first two foods in your list:")
        print(foods[:2])
 
    #Prompt user if they want to play again
        play_Again = input("\nDo you want to play again?: ")
       
    #Display a simple outro
        print("\nThank you for play this funny game!")

main()
