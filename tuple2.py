groups=[('vesey', 4, ' fifth march ', ' leisrue centre', ' gold'), (' gooblagoon', 1, ' 5th april', ' arkansas', ' gold'), (' creek ', 3, ' eighth of may', ' new york', 'silver'), (' gold house', 8, ' 9th of april', ' london', ' bronze'), (' red house', 4, ' 9th of jul', 'derby', 'gold')]
groupname=input("Enter name of the group")
for i in groups:
    if groupname in i:
        print(i)