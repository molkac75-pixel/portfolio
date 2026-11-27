note=[12,8.5,15,9,17.5,11,6,15]
moy=sum(note)/len(note)
max=note[0]
d=[] 
"""d=[n for n in note if n>=10]"""
for i in note:
    if i>=10:
        d.append(i)
    if i>max:
        max=i
print("d=",d)
print("max=",max, "sa position est", note.index(max))
m=note[:]
m.sort(reverse=True)
print("m=",m)
b=[min(n + 3, 20)
   for n in note]
print(b)
c=note[:]
c.append(10)
c.insert(3,12)
c.remove(6)
print("c=",c,"de longueur:",len(c))
