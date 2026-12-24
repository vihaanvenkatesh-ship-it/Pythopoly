from project import move,bankruptcy,get_info

def test_move():
    assert move({"name":"Blue","money":1500,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":0,"a":0,"b":0,"c":255,"token":"B","lock":False,"in_jail":0,"x":52.5,"y":36},7)==7
    assert move({"name":"Blue","money":1500,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":8,"a":0,"b":0,"c":255,"token":"B","lock":False,"in_jail":0,"x":131,"y":36},12)==20
    assert move({"name":"Blue","money":1500,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":37,"a":0,"b":0,"c":255,"token":"B","lock":False,"in_jail":0,"x":51,"y":65.5},12)==9

def test_bankruptcy():
    assert bankruptcy({"name":"Blue","money":80,"streets":[],"railroads":[],"utilities":[],"getout":0,"sn":0,"a":0,"b":0,"c":255,"token":"B","lock":False,"in_jail":0,"x":52.5,"y":36},500,2)==True

def test_getinfo():
    assert get_info({"sn":6,"name":"Oriental Avenue","set":"cyan","price":100,"rent":6,"r1":30,"r2":90,"r3":270,"r4":400,"r5":550,"hprice":50,"house":0,"hotel":0,"o":"none","m":False})==(112,40,"V")
    assert get_info({"sn":11,"name":"St Charles Place","set":"pink","price":140,"rent":10,"r1":50,"r2":150,"r3":450,"r4":675,"r5":750,"hprice":100,"house":0,"hotel":0,"o":"none","m":False})==(146.5,47.5,"<")
    assert get_info({"sn":21,"name":"Kentucky Avenue","set":"red","price":220,"rent":18,"r1":90,"r2":250,"r3":700,"r4":875,"r5":1050,"hprice":150,"house":0,"hotel":0,"o":"none","m":False})==(139,130,"^")
    assert get_info({"sn":31,"name":"Pacific Avenue","set":"green","price":300,"rent":26,"r1":130,"r2":390,"r3":900,"r4":1100,"r5":1275,"hprice":200,"house":0,"hotel":0,"o":"none","m":False})==(58.5,122.5,">")
