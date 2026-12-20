# with open ("SAMPLE.TXT", "w") as f:
#     f.write("Hello everyone!\nI want to explore file handling in python")


# with open("SAMPLE.TXT", "r") as f1:
#     data=f1.read()
#     print(len(data))
    
with open("sample.txt","w") as f:
    f.write("python is powerfull programming language:\n it is useful for data prediction \n and in aiml")
with open ("sample.txt", "r") as f1:
    text= f1.readlines()
    print(text[2])
    