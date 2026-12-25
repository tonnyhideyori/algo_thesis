#for the demo purpose
import random
sides=range(1,101)
weights=[1/d for d in sides]
dist=[]
for i in range(0,100):
    roll=random.choices(sides,weights=weights,k=1)[0]
    dist.append(roll)
print(dist)