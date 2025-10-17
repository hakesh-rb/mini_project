import rode
def show():
    print("welcome to robbery")
    print("---------------------")
    print("1. how to robbery in bank")
    print("2.incase you got caught")
    print("3.what to do there is no money  ")
    print("4.Exit")
while True:
    show()
    cho=int(input("enter your choice(1-4):"))
    if cho == 1:
        rode.how()
    elif cho==2:
        rode.caught()
    elif cho==3:
        rode.no_money()
    elif cho==4:
        print("pls go out don't waste our valiable time")
        
