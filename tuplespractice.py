groups=[]
for i in range (5):
    groupname=input("Enter the name of the group")
    groupsize=int(input("Enter how many took part"))
    groupdate=input("When you took part")
    groupvenue=input("Where did you take part")
    groupmedal=input("What medal did you recieve")
    group=(groupname,groupsize,groupdate,groupvenue,groupmedal)
    groups.append(group)
print(groups)
