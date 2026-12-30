paragraph = "Good morning everyone. Today I want to talk about our greatest everyday gift: nature. From the trees giving us shade and oxygen to the rivers, rain, and soil that grow our food, everything we need starts here. Nature also calms us—whether it’s birds chirping in the morning, hills along the horizon, or the quiet of a garden after a long day."
wordList  = ["Good", "Hello", "Today"]
userInput = input("Enter a word: ")

if(userInput in paragraph and userInput in wordList):
    print("Word exist in both the paragraph and list")
elif(userInput in paragraph):
    print("Word exist only in the paragraph")
elif(userInput in wordList):
    print("Word exist only in the list")
else:
    print("Word doesn't exist in both the paragraph and list")
    
