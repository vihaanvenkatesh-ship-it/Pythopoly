from fpdf import FPDF,Align
from tabulate import tabulate
import random
import sys

coords=[(52.5,36),(64.5,35),(74,35),(83.5,35),(93,35),(102.5,35),(112,35),(121.5,35),(131,35),(140.5,35),(151.5,36),
    (153,47.5),(153,57),(153,66.5),(153,76),(153,85.5),(153,95),(153,104.5),(153,114),(153,123.5),(151.5,136),
    (139,136.5),(129.5,136.5),(120,136.5),(110.5,136.5),(101,136.5),(91.5,136.5),(82,136.5),(72.5,136.5),(63,136.5),(52.5,136),
    (51,122.5),(51,113),(51,103.5),(51,94),(51,84.5),(51,75),(51,65.5),(51,56),(51,46.5)]


#board spaces
streets=   [{"sn":1,"name":"Mediterranean Avenue","set":"brown","price":60,"rent":2,"r1":10,"r2":30,"r3":90,"r4":160,"r5":250,"hprice":50,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":3,"name":"Baltic Avenue","set":"brown","price":60,"rent":4,"r1":20,"r2":60,"r3":180,"r4":320,"r5":450,"hprice":50,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":6,"name":"Oriental Avenue","set":"cyan","price":100,"rent":6,"r1":30,"r2":90,"r3":270,"r4":400,"r5":550,"hprice":50,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":8,"name":"Vermont Avenue","set":"cyan","price":100,"rent":6,"r1":30,"r2":90,"r3":270,"r4":400,"r5":550,"hprice":50,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":9,"name":"Connecticut Avenue","set":"cyan","price":120,"rent":8,"r1":40,"r2":100,"r3":300,"r4":450,"r5":600,"hprice":50,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":11,"name":"St Charles Place","set":"pink","price":140,"rent":10,"r1":50,"r2":150,"r3":450,"r4":675,"r5":750,"hprice":100,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":13,"name":"States Avenue","set":"pink","price":140,"rent":10,"r1":50,"r2":150,"r3":450,"r4":675,"r5":750,"hprice":100,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":14,"name":"Virginia Avenue","set":"pink","price":160,"rent":12,"r1":60,"r2":180,"r3":500,"r4":700,"r5":900,"hprice":100,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":16,"name":"St.James Place","set":"orange","price":180,"rent":14,"r1":70,"r2":200,"r3":550,"r4":750,"r5":950,"hprice":100,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":18,"name":"Tennessee Avenue","set":"orange","price":180,"rent":14,"r1":70,"r2":200,"r3":550,"r4":750,"r5":950,"hprice":100,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":19,"name":"New York Avenue","set":"orange","price":200,"rent":16,"r1":80,"r2":220,"r3":600,"r4":800,"r5":1000,"hprice":100,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":21,"name":"Kentucky Avenue","set":"red","price":220,"rent":18,"r1":90,"r2":250,"r3":700,"r4":875,"r5":1050,"hprice":150,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":23,"name":"Indiana Avenue","set":"red","price":220,"rent":18,"r1":90,"r2":250,"r3":700,"r4":875,"r5":1050,"hprice":150,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":24,"name":"Illinois Avenue","set":"red","price":240,"rent":20,"r1":100,"r2":300,"r3":750,"r4":925,"r5":1100,"hprice":150,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":26,"name":"Atlantic Avenue","set":"yellow","price":260,"rent":22,"r1":110,"r2":330,"r3":800,"r4":975,"r5":1150,"hprice":150,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":27,"name":"Ventnor Avenue","set":"yellow","price":260,"rent":22,"r1":110,"r2":330,"r3":800,"r4":975,"r5":1150,"hprice":150,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":29,"name":"Marvin Gardens","set":"yellow","price":280,"rent":24,"r1":120,"r2":360,"r3":850,"r4":1075,"r5":1200,"hprice":150,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":31,"name":"Pacific Avenue","set":"green","price":300,"rent":26,"r1":130,"r2":390,"r3":900,"r4":1100,"r5":1275,"hprice":200,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":32,"name":"North Carolina Avenue","set":"green","price":300,"rent":26,"r1":130,"r2":390,"r3":900,"r4":1100,"r5":1275,"hprice":200,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":34,"name":"Pennsylvania Avenue","set":"green","price":320,"rent":28,"r1":150,"r2":450,"r3":1000,"r4":1200,"r5":1400,"hprice":200,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":37,"name":"Park Place","set":"blue","price":350,"rent":35,"r1":175,"r2":500,"r3":1100,"r4":1300,"r5":1500,"hprice":200,"house":0,"hotel":0,"o":"none","m":False},
            {"sn":39,"name":"Boardwalk","set":"blue","price":400,"rent":50,"r1":200,"r2":600,"r3":1400,"r4":1700,"r5":2000,"hprice":200,"house":0,"hotel":0,"o":"none","m":False}]

railroads=[{"sn":5,"name":"Reading Railroad","price":200,"r1":50,"r2":100,"r3":150,"r4":200,"o":"none","m":False},
           {"sn":15,"name":"Pennsylvania Railroad","price":200,"r1":50,"r2":100,"r3":150,"r4":200,"o":"none","m":False},
           {"sn":25,"name":"B and O Railroad","price":200,"r1":50,"r2":100,"r3":150,"r4":200,"o":"none","m":False},
           {"sn":35,"name":"Short Line Railroad","price":200,"r1":50,"r2":100,"r3":150,"r4":200,"o":"none","m":False}]

utilities=[{"sn":12,"name":"Electric Company","price":150,"r1":"4 times amount on dice","r2":"10 times amount on dice","o":"none","m":False},
           {"sn":28,"name":"Water Works","price":150,"r1":"4 times amount on dice","r2":"10 times amount on dice","o":"none","m":False}]

chance=[7,22,36]
cc=[2,17,33]

chance_cards=["Get out of Jail Free","Go to Jail","Redo landscapings: 50 for house, 100 for hotel","Receive 50 from bank","Pay 50 to each player","Move to Illinois Avenue",
              "Take a walk on Boardwalk","Advance to Go, collect 200","Advance to nearest railroad","Advance to nearest utility","Take a trip to Reading Railroad"]
cc_cards=["Get out of Jail Free","Go to Jail","Redo landscapings: 40 for house, 115 for hotel","Bank error, collect 200","Hospital fees- pay 50","Birthday: Receive 50 from each player","Advance to Go, collect 200"]
taxes=[{"sn":4,"name":"Income tax","price":200},
     {"sn":38,"name":"Super tax","price":100}]
houses=32
hotels=12
#players


blue={"name":"Blue","money":1500.0,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":0,"a":0,"b":0,"c":255,"token":"B","lock":False,"in_jail":0,"x":52.5,"y":36}
green={"name":"Green","money":1500.0,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":0,"a":0,"b":255,"c":0,"token":"G","lock":False,"in_jail":0,"x":52.5,"y":36}
yellow={"name":"Yellow","money":1500.0,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":0,"a":255,"b":255,"c":0,"token":"Y","lock":False,"in_jail":0,"x":52.5,"y":36}
red={"name":"Red","money":1500.0,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":0,"a":255,"b":0,"c":0,"token":"R","lock":False,"in_jail":0,"x":52.5,"y":36}

players=[blue,green,yellow,red]
temp_players=[blue,green,yellow,red]

def main():
    p=0
    while True:

        player=temp_players[p]
        doubles=0
        if player in players:
            print(f"{player['name']}'s turn:")
        else:
            if p==3:
                p=0
            else:
                p+=1
            continue
        while True:
            double_check=False
            set_pdf()
            if len(players)==1:
                check_exit()

            if player['lock']==True:
                throw=jail_state(player)
                if throw==0:
                    if p==3:
                        p=0 #end of list, hence moved to start of list
                    else:
                        p+=1
                    break
                else:
                    continue
            else:
                while True:
                    try:
                        option =input("To Roll- r,to build -b, to mortgage -m, to unmortgage -u, to sell buildings- s, to trade- t, to view properties -v,to exit -e:").lower().strip()
                    except (KeyboardInterrupt,EOFError):
                        check_exit()
                    else:
                        break
                if option=="e":
                    check_exit()
                if option=="b":
                    build(player)
                    continue
                elif option=="u":
                    unmortgage(player)
                    continue
                elif option=="t":
                    while True:
                        try:
                            name=input("Enter player you want to trade with (in the specified format)- Blue, Green, Yellow or Red")
                        except (KeyboardInterrupt,EOFError):
                            check_exit()
                        else:
                            break
                    check=False
                    for other in players:
                        if other['name']==name and other['name']!=player['name']:
                            check=True
                            trade(player,other)
                    if check==False:
                        print("Invalid trade")
                    continue
                elif option=="s":
                    sell(player)
                    continue
                elif option=="m":
                    mortgage(player)
                    continue

                elif option=="v":
                    view(player)
                    continue
                else:
                    rolls=roll()
                    print(player['name'],"rolled",rolls[0],"and",rolls[1])
                    throw=rolls[0]+rolls[1]

                    if rolls[0]==rolls[1] and player['lock']==False:
                         #checks for doubles rolled
                        doubles+=1
                        if doubles==3:
                            print("You rolled doubles thrice")
                            print(f"Go to Jail,{player['name']}")
                            player['lock']=True
                            player['sn']=10
                            player['x']=151.5
                            player['y']=36
                            if p==len(players)-1:
                                p=0 #end of list, hence moved to start of list
                            else:
                                p+=1
                            break
                        double_check=True

                    pos=move(player,throw)
                    check=False
                    #checks serial number
                    for street in streets:

                        if pos==street['sn']:
                            handle_street(player,pos)
                            check=True

                    for railroad in railroads:
                        if pos==railroad['sn']:
                            handle_railroad(player,pos)
                            check=True

                    for utility in utilities:
                        if pos==utility['sn']:
                            handle_utility(player,pos,throw)
                            check=True

                    for tax in taxes:
                        if pos==tax['sn']:
                            handle_tax(player,pos)
                            check=True

                    for i in chance:
                        if pos==i:
                            handle_chance(player,throw)
                            check=True

                    for i in cc:
                        if pos==i:
                            handle_cc(player)
                            check=True
                    if check==False:
                        handle_others(player,pos)

                    if double_check and not player['lock'] and player in players:
                        print("You rolled doubles")
                        set_pdf()
                        continue

                    if p==3:
                        p=0 #end of list, hence moved to start of list
                    else:
                        p+=1
                    break
                    #After performing all operations, the board is updated.
        print("\nPlayers:")
        for player in players:
            view(player)
            print()


def move(player,d):

    player['sn']+=d
    if player['sn']>39:
        print("You have crossed GO. You collect 200.")
        player['money']+=200
        player['sn']-=40

    player['x']=coords[player['sn']][0]
    player['y']=coords[player['sn']][1]
    return player['sn']

def roll():
    rollist=[]
    for _ in range(2):
        r=random.randint(1,6)
        rollist.append(r)

    return rollist

def mortgage(player):
    while True:
        view(player)
        try:
            sn=int(input("Enter serial number of property to mortage:"))
        except ValueError:
            pass
        except (KeyboardInterrupt,EOFError):
            check_exit()
        else:
            check=False
            if len(player['streets'])!=0:
                for street in player['streets']:
                    if sn==street['sn']:
                        set=[]
                        ch=False
                        for s in player['streets']:
                            if s['set']==street['set']:
                                set.append(s)
                        for s in set:
                            if s['house']>0 or s['hotel']>0:
                                ch=True
                        if ch:
                            print("Sell buildings on this color set before mortgaging")
                            break
                        if street['m']==True:
                            print("Property already mortgaged")
                            break
                        check=True
                        player['money']+=(street['price']/2)
                        street['m']=True
                        break
            if check==False and len(player['railroads'])!=0:
                for railroad in player['railroads']:
                    if sn==railroad['sn']:
                        if railroad['m']==True:
                            print("Property already mortgaged")
                            break
                        check=True
                        player['money']+=(railroad['price']/2)
                        railroad['m']=True
                        break
            if check==False and len(player['utilities'])!=0:
                for utility in player['utilities']:
                    if sn==utility['sn']:
                        if utility['m']==True:
                            print("Property already mortgaged")
                            break
                        check=True
                        player['money']+=(utility['price']/2)
                        utility['m']=True
                        break
            if check==False:
                print("Invalid input")
            else:
                print("Property Mortgaged")
            break


def unmortgage(player):
    view(player)
    try:
        sn=int(input("Enter serial number of property"))
        check=False
        property={}
        for street in player['streets']:
            if street['sn']==sn:
                check=True
                property=street
                break
        for railroad in player['railroads']:
            if railroad['sn']==sn:
                check=True
                property=railroad
                break
        for utility in player['utilities']:
            if utility['sn']==sn:
                check=True
                property=utility
                break
        if check==False:
            raise ValueError
        if property['m']==False:
            raise ValueError
        if player['money']<=(property['price']/2)*1.1:
            raise ValueError

    except ValueError:
        print("Invalid input, maybe you don't own such property, property is already unmortgaged or you don't have enough funds?")
    except (KeyboardInterrupt,EOFError):
        check_exit()
    else:
        player['money']-=int((property['price']/2)*1.1)
        property['m']=False
        print(property['name'],"is unmortgaged.")



def unmortgage_new(player,property):
    while True:

        print(player['name'],"-for",property['name'],":")
        while True:
            try:
                choice=input("k- keep mortgage (pay 10 percent of mortgage fee), r-repay mortgage (pay 110 percent of mortgage fee)")
            except (KeyboardInterrupt,EOFError):
                check_exit()
            else:
                break
        if choice=="r":
            try:
                if player['money']<=(property['price']/2)*1.1:
                    raise ValueError
            except ValueError:
                print("You don't have enough funds to repay the mortgage, please keep the mortgage")
                pass
            else:
                print(property['name'],"is fully unmortgaged")
                property['m']=False
                player['money']-=int(property['price']/2)*1.1
                break
        else:
            print(property['name'],"is kept mortgaged")
            player['money']-=int(property['price']/2)*0.1
            break




def trade(player,other):
    offer1=offers(player)
    offer2=offers(other)
    check=True
    if (offer1[2]!=0 and offer2[2]!=0) and (offer1[2]!=offer2[2]):
        print("Invalid trade: can't loan money")
        check=False
        player['money']+=offer1[2]
        other['money']+=offer2[2]
        player['getout']+=offer1[1]
        other['getout']+=offer2[1]
        for i in offer1[0]:
            for street in streets:
                if i==street['sn']:
                    player['streets'].append(street)
                    if street['m']==True:
                        unmortgage_new(player,street)
            for railroad in railroads:
                if i==railroad['sn']:
                    player['railroad'].append(railroad)
                    if railroad['m']==True:
                        unmortgage_new(player,railroad)
            for utility in utilities:
                if i==utility['sn']:
                    player['utilities'].append(utility)
                    if utility['m']==True:
                        unmortgage_new(player,utility)
        for i in offer2[0]:
            for street in streets:
                if i==street['sn']:
                    other['streets'].append(street)
                    if street['m']==True:
                        unmortgage_new(other,street)
            for railroad in railroads:
                if i==railroad['sn']:
                    other['railroad'].append(railroad)
                    if railroad['m']==True:
                        unmortgage_new(other,railroad)
            for utility in utilities:
                if i==utility['sn']:
                    other['utilities'].append(utility)
                    if utility['m']==True:
                        unmortgage_new(other,utility)
    if check==True:
        player['money']+=offer2[2]
        other['money']+=offer1[2]
        player['getout']+=offer2[1]
        other['getout']+=offer1[1]
        for i in offer1[0]:
            for street in streets:
                if i==street['sn']:
                    street['o']=other['name']
                    other['streets'].append(street)
            for railroad in railroads:
                if i==railroad['sn']:
                    railroad['o']=other['name']
                    other['railroads'].append(railroad)
            for utility in utilities:
                if i==utility['sn']:
                    utility['o']=other['name']
                    other['utilities'].append(utility)
        for i in offer2[0]:
            for street in streets:
                if i==street['sn']:
                    street['o']=player['name']
                    player['streets'].append(street)
            for railroad in railroads:
                if i==railroad['sn']:
                    railroad['o']=player['name']
                    player['railroad'].append(railroad)
            for utility in utilities:
                if i==utility['sn']:
                    utility['o']=player['name']
                    player['utilities'].append(utility)


def offers(player):
    offer=[]
    prop=[]
    print(player['name'],":")
    while True:
        view(player)
        try:
            index=int(input("Enter serial number of property for trade, Enter 'stop' or an alphabet to stop: "))
            check=False
            for street in player['streets']:
                if street['sn']==index:
                    if street['house']==0 and street['hotel']==0:
                        check=True
                        player['streets'].remove(street)
                    else:
                        print("Sell buildings before trading")

            for railroad in player['railroads']:
                if railroad['sn']==index:
                    check=True
                    player['railroads'].remove(railroad)

            for utility in player['utilities']:
                if utility['sn']==index:
                    check=True
                    player['utilities'].remove(utility)

            if not check:
                print("Invalid index")
                continue

        except ValueError:
            break
        except (EOFError,KeyboardInterrupt):
            check_exit()
        else:
            prop.append(index)
    offer.append(prop)
    if player['getout']>0:
        while True:
            try:
                getout=int(input("Enter number of Get out of Jail Free cards for trade:"))
                if getout>player['getout']:
                    print("Not enough Get out of Jail Free Cards")
                    continue
            except ValueError:
                print("Invalid input")
                pass
            except (KeyboardInterrupt,EOFError):
                check_exit()
            else:
                offer.append(getout)
                player['getout']-=getout
                break
    else:
        offer.append(0)
    while True:
        try:
            amt=int(input("Enter amount to trade:"))
            if amt>player['money']:
                print("You don't have",amt,"money")
                continue
        except ValueError:
            print("Invalid Input")
            pass
        except (KeyboardInterrupt,EOFError):
            check_exit()
        else:
            offer.append(amt)
            player['money']-=amt
            break
    return offer


def build(player):
    view(player)
    global houses
    global hotels
    print("Houses available:",houses)
    print("Hotels available:",hotels)
    try:
        sn=int(input("Enter serial number of property you want to build house/hotel:"))
        check=False
        set=""
        for property in player['streets']:
            if property['sn']==sn:
                if property['m']:
                    print("The property is mortgaged, cannot build on it.")
                    raise ValueError
                check=True
                set=property['set']
                break
        if check==False:
            print("You don't own this property.")
            raise ValueError
        color_set=[]
        for property in player['streets']:
            if property['set']==set:
                color_set.append(property)
        for property in color_set:
            if property['set']=="brown" or property['set']=="blue":
                if len(color_set)!=2:
                    print("You don't own a color set to build.")
                    raise ValueError
            else:
                if len(color_set)!=3:
                    print("You don't own a color set to build")
                    raise ValueError
        houselist=[]
        for property in color_set:
            if property['sn']!=sn:
                if property['hotel']==1:
                    houselist.append(5)
                else:
                    houselist.append(property['house'])


        for property in color_set:
            if property['sn']==sn:

                if property['set']=="brown" or property['set']=="blue":

                    if property['house']>houselist[0]:
                        print("Cannot build unevenly.")
                        raise ValueError
                else:
                    if property['house']>houselist[0] or property['house']>houselist[1]:
                        print("Cannot build unevenly")
                        raise ValueError
                if player['money']<=property['hprice']:
                    print("You don't have enough money to build.")
                    raise ValueError
                if property['hotel']==1:
                    print("Cannot build further.")
                    raise ValueError

                if property['house']==4 and property['hotel']==0 and hotels==0 :
                    print("Not enough hotels available.")
                    raise ValueError

                if property['house']<4 and houses==0:
                    print("Not enough houses available.")
                    raise ValueError
                break


    except ValueError:
        print("Invalid input.")
    except (KeyboardInterrupt,EOFError):
        check_exit()

    else:
        for property in color_set:
            if property['sn']==sn:
                if property['house']==4:
                    property['house']=0
                    property['hotel']+=1
                    houses+=4
                    hotels-=1
                    print(player['name'],"bought a hotel on",property['name'],"for",property['hprice'])
                else:
                    property['house']+=1
                    houses-=1
                    print(player['name'],"bought a house on",property['name'],"for",property['hprice'])
                player['money']-=property['hprice']
                break


def sell(player):
    view(player)
    global houses
    global hotels
    print("Houses available:",houses)
    print("Hotels available:",hotels)
    try:
        sn=int(input("Enter serial number of property you want to sell house/hotel:"))
        set=""
        color_set=[]
        check=False
        for street in player['streets'] :
            if street['sn']==sn:
               check=True
               if street['house']==0 and street['hotel']==0:
                   print("No more buildings on this property to sell")
                   raise ValueError
               set=street['set']
               break
        if check==False:
            print("You don't own this property.")
            raise ValueError
        for street in player['streets']:
            if street['set']==set and street['sn']!=sn:
                color_set.append(street)
        houselist=[]
        for street in color_set:
            if street['sn']!=sn:
                if street['hotel']==0:
                    houselist.append(street['house'])
                else:
                    houselist.append(5)
        for street in player['streets']:
            if street['sn']==sn:
                if street['set'] not in ("brown","blue"):
                    if (street['house']<color_set[0]['house'] or street['house']<color_set[1]['house']) and street['hotel']==0:
                        print("Cannot sell unevenly.")
                        raise ValueError
                else:
                    if street['house']<color_set[0]['house']  and street['hotel']==0:
                        print("Cannot sell unevenly.")
                        raise ValueError

                if street['hotel']==1 and houses<4:
                    print("Not enough houses available to replace the hotel.")
                    raise ValueError

                break

    except ValueError:
        print("Invalid input")
    except (KeyboardInterrupt,EOFError):
        check_exit()

    else:

        for street in player['streets']:
            if street['sn']==sn:
                if street['hotel']==1:
                    street['house']=4
                    street['hotel']=0
                    houses-=4
                    hotels+=1

                else:
                    street['house']-=1
                    print("sold")
                    houses+=1
                player['money']+=(street['hprice']//2)
                break


def jail_state(player):
    #If has a get out of jail free card, can use
    #Can pay 50 to get out
    #Rolls doubles to get out of jail free.
    #Or can stay in jail.

    if player['in_jail']>0:
        print(player['name'],"has stayed in jail for total",player['in_jail'],"turns")
    while True:
        try:
            option=input("To Use get out of jail free card-g,To Pay 50-p, To Roll doubles-r ,To Stay in jail -j ").strip().lower()
        except (KeyboardInterrupt,EOFError):
            check_exit()
        else:
            break
    match option:
        case "g":
            if player['getout']>0:
                print("Used a Get out of Jail Free card.")
                player['getout']-=1
                player['lock']=False
                player['in_jail']=0
                check=False
                for card in chance_cards:
                    if card=="Get out of Jail Free":
                        check=True
                        break
                if check==False:
                    chance_cards.append("Get out of Jail Free")
                else:
                    cc_cards.append("Get out of Jail Free")

                return 1

            else:
                print("You don't have a Get out of Jail Free card. Hence stay in jail.")
                player['in_jail']+=1
        case "p":
            if player['money']>50:
                print("You have paid 50 to get out of jail")
                player['money']-=50
                player['lock']=False
                player['in_jail']=0
                return 1
            else:
                print("You don't have enough money. Hence stay in jail.")
                player['in_jail']+=1
        case "r":
            rolls=roll()
            print(rolls[0],"and",rolls[1])
            if rolls[0]==rolls[1]:
                print("Rolled a double, get out of jail.")
                player['lock']=False
                player['in_jail']=0
                return 1
            else:
                print("Didn't roll a double, stay in jail.")
                player['in_jail']+=1

        case _:
            print("Staying in jail.")
            player['in_jail']+=1

    if player['in_jail']==3 :
        player['in_jail']=0
        print("You have stayed in jail for three turns, must pay 50")
        state=False
        if player['money']<=50:
            state=bankruptcy(player,50,1)
        player['money']-=50
        if state==True:
            print("You are bankrupt,",player['name'])
            player['money']=0
            players.remove(player)
        else:
            player['lock']=False
            return 1
    return 0


def handle_street(player,pos):
    for street in streets:
        if street['sn']==pos:
            print("You landed on",street['name'])
            if street['o']=="none":
                view_property(street,1)
                while True:
                    try:
                        choice=input("Do you want to buy the property? y/n: ").strip().lower()
                    except (KeyboardInterrupt,EOFError):
                        check_exit()
                    else:
                        break
                if choice=="y":
                    if player['money']>street['price']:
                        buy_property(player,street,street['price'],1)
                    else:
                        print("You don't have enough money, street is being auctioned.")
                        auction(player,street,1)
                else:
                    print("Street is being auctioned.")
                    auction(player,street,1)
            elif street['o']==player['name']:
                print("You own this property")
            else:
                for other in players:
                    if other['name']==street['o']:
                        if street['m']==True:
                            print("This property is mortgaged, no rent can be collected")
                        else:
                            print(other['name'],"owns this street. Pay them rent.")
                            count=0
                            for prop in other['streets']:
                                if prop['set']==street['set']:
                                    count+=1
                            if count==3 and street['house']==0 and street['hotel']==0:
                                rent(player,other,street['rent']*2)
                            elif street['house']==1:
                                rent(player,other,street['r1'])
                            elif street['house']==2:
                                rent(player,other,street['r2'])
                            elif street['house']==3:
                                rent(player,other,street['r3'])
                            elif street['house']==4:
                                rent(player,other,street['r4'])
                            elif street['hotel']==1:
                                rent(player,other,street['r5'])
                            else:
                                rent(player,other,street['rent'])
                        break
            break



def handle_railroad(player,pos):
    for railroad in railroads:
        if railroad['sn']==pos:
            print("You landed on",railroad['name'])
            if railroad['o']=="none":
                view_property(railroad,2)
                while True:
                    try:
                        choice=input("Do you want to buy the property? y/n: ").strip().lower()
                    except (KeyboardInterrupt,EOFError):
                        check_exit()
                    else:
                        break
                if choice=="y":
                    if player['money']>railroad['price']:
                        buy_property(player,railroad,railroad['price'],2)
                    else:
                        print("You don't have enough money, railroad is being auctioned")
                        auction(player,railroad,2)
                else:
                    print("Railroad is being auctioned")
                    auction(player,railroad,2)
            elif railroad['o']==player['name']:
                print("You own this property")
            else:
                for other in players:
                    if other['name']==railroad['o']:
                        if railroad['m']==True:
                            print("This property is mortgaged, no rent can be collected")
                        else:
                            print(other['name'],"owns this railroad. Pay them rent.")
                            count=len(other['railroads'])
                            if count==1:
                                rent(player,other,railroad['r1'])
                            elif count==2:
                                rent(player,other,railroad['r2'])
                            elif count==3:
                                rent(player,other,railroad['r3'])
                            else:
                                rent(player,other,railroad['r4'])
                        break
            break


def handle_utility(player,pos,throw):
    for utility in utilities:
        if utility['sn']==pos:
            print("You landed on",utility['name'])
            if utility['o']=="none":
                view_property(utility,3)
                while True:
                    try:
                        choice=input("Do you want to buy this property? y/n: ").strip().lower()
                    except (KeyboardInterrupt,EOFError):
                        check_exit()
                    else:
                        break
                if choice=="y":
                    if player['money']>utility['price']:
                        buy_property(player,utility,utility['price'],3)
                    else:
                        print("You don't have enough money, utility is being auctioned")
                        auction(player,utility,3)
                else:
                    print("Utility is being auctioned")
                    auction(player,utility,3)
            elif utility['o']==player['name']:
                print("You own this property")
            else:
                for other in players:
                    if other['name']==utility['o']:
                        if utility['m']==True:
                            print("This property is mortgaged, no rent can be collected")
                        else:
                            print(other['name'],"owns this utility. Pay them rent.")
                            count=len(other['utilities'])
                            if count==1:
                                rent(player,other,4*throw)
                            else:
                                rent(player,other,10*throw)
                        break
            break


def handle_tax(player,pos):

    for tax in taxes:
        if tax['sn']==pos:
            print(tax['name'],"! Pay",tax['price'])
            state=False
            if player['money']<=tax['price']:
                state=bankruptcy(player,tax['price'],1)
            player['money']-=tax['price']
            if state==True:
                player['money']=0
                print("You are bankrupt,",player['name'])
                players.remove(player)
            break


def handle_others(player,pos):
    if pos==30:
        print("Go to Jail,",player['name'])
        player['sn']=10
        player['x']=151.5
        player['y']=36
        player['lock']=True
    elif pos==10:
        print("You are visiting Jail,",player['name'])
    elif pos==20:
        print("Free Parking!")
    else:
        print("You are on GO,",player['name'],". Collected 200")


def handle_chance(player,throw):
    print("Chance!")
    random.shuffle(chance_cards)
    r=random.choice(chance_cards)
    print(r)

    match r:
        case "Get out of Jail Free":
            player['getout']+=1
            chance_cards.remove("Get out of Jail Free")
        case "Go to Jail":

            player['lock']=True
            player['sn']=10
            player['x']=151.5
            player['y']=36
        case "Redo landscapings: 50 for house, 100 for hotel":
            amt=0
            state=False
            for street in player['streets']:
                amt+=50*street['house']
                amt+=100*street['hotel']
            print("You owe the bank",amt)
            if player['money']<=amt:
                state=bankruptcy(player,amt,1)
            player['money']-=amt
            if state==True:
                print("You are bankrupt,",player['name'])
                player['money']=0
                players.remove(player)
        case "Receive 50 from bank":
            player['money']+=50
        case "Pay 50 to each player":
            for other in players:
                if player['name']==other['name']:
                    continue
                rent(player,other,50)
        case "Move to Illinois Avenue":
            if player['sn']>=24:
                player['money']+=200
                print("You passed GO, collect 200")
            player.update({"sn":24,"x":110.5,"y":136.5})
            handle_street(player,24)
        case "Take a walk on Boardwalk":
            player.update({"sn":39,"x":51,"y":46.5})
            handle_street(player,39)
        case "Advance to Go, collect 200":
            player.update({"sn":0,"x":52.5,"y":36})
            player['money']+=200
        case "Advance to nearest railroad":
            if player['sn']==7:
                player.update({"sn":15,"x":153,"y":85.5})
                handle_railroad(player,15)
            elif player['sn']==22:
                player.update({"sn":25,"x":101,"y":136.5})
                handle_railroad(player,25)
            else:
                player.update({"sn":5,"x":102.5,"y":35})
                print("You passed GO! Collect 200")
                player['money']+=200
                handle_railroad(player,5)
        case "Advance to nearest utility":
            if player['sn']==7:
                player.update({"sn":12,"x":153,"y":57})
                handle_utility(player,12,throw)
            elif player['sn']==22:
                player.update({"sn":28,"x":72.5,"y":136.5})
                handle_utility(player,28,throw)
            else:
                player.update({"sn":12,"x":153,"y":57})
                print("You passed GO! Collect 200")
                player['money']+=200
                handle_utility(player,12,throw)
        case "Take a trip to Reading Railroad":
            player.update({"sn":5,"x":102.5,"y":35})
            print("You passed GO! Collect 200")
            player['money']+=200
            handle_railroad(player,5)


def handle_cc(player):
   print("Community Chest!")
   r=random.choice(cc_cards)
   print(r)
   match r:

       case "Get out of Jail Free":
           player['getout']+=1
           cc_cards.remove("Get out of Jail Free")
       case "Go to Jail":
           player.update({"lock":True,"sn":10,"x":151.5,"y":36})
           player['lock']=True
           player['sn']=10
           player['x']=151.5
           player['y']=36
       case "Redo landscapings: 40 for house, 115 for hotel":
           state=False
           amt=0
           for street in player['streets']:
                amt+=40*street['house']
                amt+=115*street['hotel']
           print("You owe the bank",amt)
           if player['money']<=amt:
                state=bankruptcy(player,amt,1)
           player['money']-=amt
           if state==True:
                print("You are bankrupt,",player['name'])
                player['money']=0
                players.remove(player)

       case "Bank error, collect 200":
           player['money']+=200
       case "Hospital fees- pay 50":
           state=False
           if player['money']<=50:
               state=bankruptcy(player,50,1)
           player['money']-=50
           if state==True:
               print("You are bankrupt,",player['name'])
               player['money']=0
               players.remove(player)
       case "Birthday: Receive 50 from each player":
           for other in players:
               if player['name']==other['name']:
                   continue
               rent(other,player,50)
       case "Advance to Go, collect 200":
           player.update({"sn":0,"x":52.5,"y":36})
           player['sn']=0
           player['x']=52.5
           player['y']=36
           player['money']+=200


def buy_property(player,property,price,type):
    player['money']-=price
    property['o']=player['name']
    if type==1:
        player['streets'].append(property)
    elif type==2:
        player['railroads'].append(property)
    else:
        player['utilities'].append(property)
    print(player['name'],"has bought",property['name'],"for",price)


def rent(player,other,amt):
    print(player['name'],"owes",other['name'],amt)
    state=False
    other['money']+=amt
    if player['money']<=amt:
        state=bankruptcy(player,amt,2)
    player['money']-=amt

    print(player['name'],"paid",other['name'],amt)
    if state==True:
        player['money']=0
        print("You are bankrupt,",player['name'])
        players.remove(player)



def auction(player,property,type):
    bid=int(property['price']/2)
    print("Starting bid must be greater than",bid)
    participants=[]
    for p in players:
        participants.append(p)
    if property['m']==True:
        participants.remove(player)
    winner=""
    while True:
        skip_count=0
        for p in players:

            if p not in participants :
                continue
            print("Current bidder:",p['name'])
            print("Current bid=",bid)
            if p['name']==winner:
                print(p['name'],"doesn't have to bid")
                continue
            while True:
                try:
                    choice=input("Enter a bid more than current bid to bid, enter s to skip, enter any other to exit: ")
                except (KeyboardInterrupt,EOFError):
                    check_exit()
                else:
                    break
            if choice.isdigit():
                pbid=int(choice)
                if pbid>bid:
                    if pbid>=p['money']:
                        print("Insufficient funds,",p['name'],"exits")
                        participants.remove(p)
                    else:
                        bid=pbid
                        winner=p['name']
                else:
                    print("Bid less than current bid,",p['name'],"exits")
                    participants.remove(p)
            elif choice=="s":
                print(p['name'],"skips bidding")
                skip_count+=1

            else:
                print(p['name'],"exits")
                participants.remove(p)

        if skip_count==len(participants) and bid==int(property['price']/2):
            print("All players skipped, no one buys",property['name'])
        elif (skip_count==len(participants)-1 or len(participants)==1)and bid>10:
            for m in participants:
                if m['name']==winner:
                    print(winner,"wins the bid at",bid)
                    buy_property(m,property,bid,type)
                    break
                if property['m']==True:
                    unmortgage_new(m,property)
        elif len(participants)==0:
            print("All players exited, no one buys",property['name'])
        else:
            continue
        break


def bankruptcy(player,amt,code):
    while player['money']<amt :
        print("Money owed exceeds the money you currently have. Try raising more money.")
        view(player)
        if player['getout']==0 and len(player['streets'])==0 and len(player['utilities'])==0 and len(player['railroads'])==0:
            return True
        while True:
            try:
                choice=input("Mortgage property- m, Sell buildings-s, Sell Get out of Jail Free Cards-g: ").strip().lower()
            except (KeyboardInterrupt,EOFError):
                check_exit()
            else:
                break
        match choice:
            case "g":
                player['getout']-=1
                player['money']+=50
                check=False
                for card in chance_cards:
                    if card=="Get out of Jail Free":
                        check=True
                        break
                if check==False:
                    chance_cards.append("Get out of Jail Free")
                else:
                    cc_cards.append("Get out of Jail Free")
                print("Sold a Get out of Jail Free card for 50")
            case "s":
                sell(player)
            case "m":
                mortgage(player)
            case _:
                print("Invalid choice")
        check=False
        for street in player['streets']:
            if street['m']==False:
                check=True
        for railroad in player['railroads']:
            if railroad['m']==False:
                check=True
        for utility in player['utilities']:
            if utility['m']==False:
                check=True
        if amt>player['money'] and (check==True or player['getout']>0):
            continue
        if player['money']>amt:
            return False
        if amt>player['money'] and check==False and player['getout']==0:
            if code==1:
                print(player['name'],"is bankrupt owing the bank, hence all properties being put up for auction")
                for s in player['streets']:

                    auction(player,s,1)
                for r in player['railroads']:

                    auction(player,r,2)
                for u in player['utilities']:

                    auction(player,u,3)
            else:
                renter={}
                for other in players:
                    check=False
                    for street in other['streets']:
                        if street['sn']==player['sn']:
                            renter=other
                            check=True
                    for railroad in other['railroads']:
                        if railroad['sn']==player['sn']:
                            renter=other
                            check=True
                    for utility in other['utilities']:
                        if utility['sn']==player['sn']:
                            renter=other
                            check=True
                    if check==True:
                        break
                mstreet=[]
                mrail=[]
                mutil=[]
                for street in player['streets']:
                    street['o']=renter['name']

                    renter['streets'].append(street)
                    mstreet.append(street)
                    unmortgage_new(renter,street)
                for railroad in player['railroads']:
                    railroad['o']=renter['name']

                    renter['railroads'].append(railroad)
                    mrail.append(railroad)
                    unmortgage_new(renter,railroad)
                for utility in player['utilities']:
                    utility['o']=renter['name']

                    renter['utilities'].append(utility)

                    unmortgage_new(renter,utility)
                    mutil.append(utility)
                for s in mstreet:
                    player['streets'].remove(s)

                for r in mrail:
                    player['railroads'].remove(r)

                for u in mutil:
                    player['utilities'].remove(u)

                return True
            break


def set_pdf():
    pdf= FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=16)
    pdf.image("monopoly.jpg", x=Align.C,y=30, w=120)
    for player in players:
        pdf.set_text_color(player['a'],player['b'], player['c'])
        pdf.set_xy(player['x'],player['y'])
        pdf.cell(w=0,h=10,text=player['token'],align="L")

    pdf.set_font("Helvetica",size=10)
    for street in streets:
        info=get_info(street)
        pdf.set_xy(info[0],info[1])
        pdf.set_text_color(0,255,0)
        pdf.cell(w=0,h=10,text=info[2]*street['house'],align="L")
        pdf.set_xy(info[0],info[1])
        pdf.set_text_color(255,0,0)
        pdf.cell(w=0,h=10,text=info[2]*street['hotel'],align="L")

    pdf.output("monopoly.pdf")

def get_info(street):
    if 0<street['sn']<10:
        return(coords[street['sn']][0],40,"v")
    elif 10<street['sn']<20:
        return(146.5,coords[street['sn']][1],"<")
    elif 20<street['sn']<30:
        return(coords[street['sn']][0],130,"^")
    else:
        return(58.5,coords[street['sn']][1],">")


def view(player):
    print("Name:",player['name'])
    print("Money:",player['money'])
    print("Get out of Jail Free Cards:",player['getout'])
    if len(player['streets']) !=0:
        print("Streets:")
        print(tabulate(player['streets'],headers={"sn":"Serial","name":"Name","set":"Set","price":"Price","rent":"Rent","r1":"1house","r2":"2house",
                                                  "r3":"3house","r4":"4house","r5":"Hotel rent","hprice":"House cost","house":"Houses",
                                                  "hotel":"Hotels ","o":"Owner","m":"Mortgage"},tablefmt="grid"))

    if len(player['railroads'])!=0:
        print("Railroads:")
        print(tabulate(player['railroads'],headers={"sn":"Serial","name":"Name","price":"Price","r1":"Rent-1 owned","r2":"Rent-2 owned","r3":"Rent-3 owned","r4":"Rent-4 owned",
                                                    "o":"Owner","m":"Mortgage"},tablefmt="grid"))

    if len(player['utilities'])!=0:
        print("Utilities:")
        print(tabulate(player['utilities'],headers={"sn":"Serial","name":"Name","price":"Price","r1":"Rent-1 owned","r2":"Rent-2 owned","o":"Owner","m":"Mortgage"},tablefmt="grid"))

def view_property(property,code):
    plist=[property]
    if code==1:
         print(tabulate(plist,headers={"sn":"Serial","name":"Name","set":"Set","price":"Price","rent":"Rent","r1":"1house","r2":"2house",
                                        "r3":"3house","r4":"4house","r5":"Hotel rent","hprice":"House cost","house":"Houses",
                                        "hotel":"Hotels ","o":"Owner","m":"Mortgage"},tablefmt="grid"))
    elif code==2:
        print(tabulate(plist,headers={"sn":"Serial","name":"Name","price":"Price","r1":"Rent-1 owned","r2":"Rent-2 owned","r3":"Rent-3 owned","r4":"Rent-4 owned",
                                      "o":"Owner","m":"Mortgage"},tablefmt="grid"))
    else:
        print(tabulate(plist,headers={"sn":"Serial","name":"Name","price":"Price","r1":"Rent-1 owned","r2":"Rent-2 owned","o":"Owner","m":"Mortgage"},tablefmt="grid"))


def check_exit():
    if len(players)==1:
        print("Only one player remains.")
    else:
        print("You have either pressed e to exit, or KeyboardInterrupt or EOFError has been caused through pressing Ctrl+C, Ctrl+D, or something similar.")
    check=False
    count_yes=0
    count_no=0
    count_skip=0
    for player in players:
        if len(players)==1:
            check=True
            break
        print(player['name'])
        try:
            choice=input("Do you want to exit? y or n, press any other letter to skip:").lower()
        except (KeyboardInterrupt,EOFError):
            count_yes+=1
        else:
            if choice=="y":
                count_yes+=1
            elif choice=="n":
                count_no+=1
            else:
                count_skip+=1
    if (count_yes>count_no and count_yes>count_skip) or check==True:
        view(blue)
        view(green)
        view(yellow)
        view(red)

        for player in players:
            for street in player['streets']:
                if street['m']==True:
                    player['money']+=int(street['price']/2)
                else:
                    player['money']+=street['price']
                player['money']+=street['hprice']*(street['house']+5*street['hotel'])
            for railroad in player['railroads']:
                if railroad['m']==True:
                    player['money']+=int(railroad['price']/2)
                else:
                    player['money']+=railroad['price']
            for utility in player['utilities']:
                if utility['m']==True:
                    player['money']+=int(utility['price']/2)
                else:
                    player['money']+=utility['price']
        amt=[blue['money'],green['money'],yellow['money'],red['money']]
        winamt=max(amt)
        print("After revaluation:")
        for player in players:
            if player['money']==winamt:
                print("Winner:",player['name'])
                break
        sys.exit()

if __name__=="__main__":
    main()
