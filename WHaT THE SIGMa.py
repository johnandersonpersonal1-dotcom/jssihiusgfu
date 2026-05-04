file = open("Codingal.txt", "r")
Counter = 0

Content = file.read()





CoList = Content.split("\n")

for i in CoList:
    if i:
        Counter += 1

print("Number of lines in the file is: ", Counter)