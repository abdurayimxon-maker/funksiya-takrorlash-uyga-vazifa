def tozalash(mylist):
    yangi_list = []
    for soz in mylist:
        if soz != "" and soz not in yangi_list:
            yangi_list.append(soz)
    return yangi_list


mylist = ["olma", "", "olma", "gilos", ""]
mylist = tozalash(mylist)
print("mylist =", mylist)
