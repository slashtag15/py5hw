wet=int(input("how cold is it(0=not at all,1=a little,2=very ):-"))
if wet>0:
    if wet>1:
        print("you should wear heavy cloths")
    else:
        print("you should wear modratly light cloths")
else:
    print("you should wear light cloths")