for i in range(1,100):
    if i%3==0 and i%5==0:
        print("ZippUpp")
    elif i%3==0:
        print("Zipp")
    elif i%5==0:
        print("Upp")
    else:
        print(i)