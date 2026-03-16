total = 0

nameoffile = input("nameoffile")
file = open(nameoffile+".txt","a")

while True:
    text = input()

    if text == "finish":
        break
    words = text.split()
    total+= len(words)
    file.write(text + "\n")

    print ("work saved")
    
file.close()
print("you wrote:",total, "words")