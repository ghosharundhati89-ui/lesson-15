with open("repeated.txt","r") as file1:
    data=file1.readlines()
    print("words in this file are")
    for line in data:
          word=line.split()
          print(word)
file1.close()          