"""
What's reality? I don't know. When my bird was looking at my computer
monitor I thought, "That bird has no idea what he's looking at." And
yet what does the bird do? Does he panic? No, he can't really panic,
he just does the best he can. Is he able to live in a world where
he's so ignorant? Well, he doesn't really have a choice. Yeah, he can
kinda live. Usually the bird is okay even though he doesn't understand
the world. He can kinda learn what's safe and what's dangerous. That's
where I've been living. You're that bird looking at the monitor, and
you're thinking to yourself, "I can figure this out." Maybe you have
some bird ideas. Maybe that's the best you can do.
"""
"""
getgeschwister(id,index) jüngstes 1, 2jüngstes 2; ältestes -1, 2ältestes-2
getopa(id,väter/mütterlicherseits) vater = true; mutter=false
int, int
int boolean
seite: väter/mütterlicherseits
"""
import sqlite3
#1=männlich 0=weiblich
def getindex(index,result):
   # print("getIndex gets this: ",result)
    infos= []
    for i in result:
        conn = sqlite3.connect("treelist.sqlite")
        cur = conn.cursor()
        cur.execute("SELECT uuid,lebensalter FROM trees WHERE uuid=?", (i[0],))
        infos.append(cur.fetchall()[0])
        #print(infos)
    infos.sort(key=lambda x: x[1])
    result = infos[index]
    result = result[0]
    return result

def getkind(id,index,geschlecht,amount):
    conn = sqlite3.connect("treelist.sqlite")
    cur = conn.cursor()
    if amount is None:
        if geschlecht == "weiblich":
            cur.execute("SELECT uuid FROM trees WHERE vater=? OR mutter=? AND geschlecht=0", (id,id))
        else:
            cur.execute("SELECT uuid FROM trees WHERE vater=? OR mutter=? AND geschlecht=1", (id,id))
        result = cur.fetchall()
        result = getindex(index,result)
    else:
        result = []
        cur.execute("SELECT uuid FROM trees WHERE vater=? OR mutter=?",(id,id,))
        re = cur.fetchall()
        print(re)
        for i in re:
            result.append(i[0])
    return result

def gethalbgeschwister(id,index,geschlecht,seite):
    pass
def getelternteil(id,index,geschlecht,amount):
    conn = sqlite3.connect("treelist.sqlite")
    cur = conn.cursor()
    if amount is None:
        if index is None:
            if geschlecht == "weiblich":
                cur.execute("SELECT mutter FROM trees WHERE uuid=?", (id,))
            else: #"männlich" oder irgenwas anderes
                cur.execute("SELECT vater FROM trees WHERE uuid=?", (id,))
            result = cur.fetchall()[0][0]
        else:
            cur.execute("SELECT vater FROM trees WHERE uuid=?", (id,))
            result = cur.fetchall()
            cur.execute("SELECT mutter FROM trees WHERE uuid=?", (id,))
            result.append(cur.fetchall()[0])
            result = getindex(index,result)
    else:
        result = []
        cur.execute("SELECT mutter FROM trees WHERE uuid=?", (id,))
        re = cur.fetchall()
        cur.execute("SELECT vater FROM trees WHERE uuid=?", (id,))
        re.append(cur.fetchall()[0])
        for i in re:
            result.append(i[0])

    return result


def getgeschwister(id,index,geschlecht,amount):
    #wenn zwei das gleiche alter haben wird die kleinste id returned !!!
    conn = sqlite3.connect("treelist.sqlite")
    cur = conn.cursor()
    eltern = getelternteil(id,None,None,"sumthingIDKanythingWorks")
    eltern = *eltern,
    #print(eltern)
    if amount is None:
        print("amount is none")
        if geschlecht == "weiblich":
            print("geschlecht ist weiblich")
            cur.execute(f"SELECT uuid FROM trees WHERE (vater IN {eltern} OR mutter IN {eltern}) AND geschlecht=0")
        elif geschlecht is not None:
            print("geschlecht ist männlich")
            cur.execute(f"SELECT uuid FROM trees WHERE (vater IN {eltern} OR mutter IN {eltern}) AND geschlecht=1")
        else:
            print("geschlecht is None")
            cur.execute(f"SELECT uuid FROM trees WHERE (vater IN {eltern} OR mutter IN {eltern})")
        result = cur.fetchall()
        result = getindex(index,result)
    else:
        print("amount is not none")
        if geschlecht is None:
            print("geschlecht is none")
            cur.execute(f"SELECT uuid FROM trees WHERE (vater IN {eltern} OR mutter IN {eltern})")
        elif geschlecht == "weiblich":
            print("geschlecht ist weiblich")
            cur.execute(f"SELECT uuid FROM trees WHERE (vater IN {eltern} OR mutter IN {eltern}) AND geschlecht=0")
        else:
            print("geschlecht ist männlich")
            cur.execute(f"SELECT uuid FROM trees WHERE (vater IN {eltern} OR mutter IN {eltern}) AND geschlecht=1")
    re = cur.fetchall()
    result = []
    for i in re:
        result.append(i[0])


    return result

print(getgeschwister(4,0,None,"sumthing"))

def getgrosselternteil(id,geschlecht,seite):
    pass
def getelterngeschwister(id,index,geschlecht,seite):   #onkel/tante
    pass
def getnibling(id,index,geschlecht,seite):#neffe/nichte
    pass
def getelterngeschwisterkinder(id,index,geschlecht,seite):
    pass
def getgeschwisterzweitengrades(id, index,geschlecht,seite):
    pass

