import os,random
from snake_ladder import Snakes
results=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"results")
os.makedirs(results,exist_ok=True)
random.seed(2021)
lists=[]
lists2=[]
for i in range(11,12):
    sl=Snakes(i,i)
    for j in range(0,1000):
        lists.append(sl.random_snakes_ladders(20))
        lists2.append(sl.random_snakes_ladders(30))
fp=open(os.path.join(results,"list_random_ladders_snakes_fixed20.txt"),"w")
for x in lists:
    fp.write(str(x)+"\n")
fp.close()
ff=open(os.path.join(results,"list_random_ladders_snakes_fixed30.txt"),"w")
for x in lists2:
    ff.write(str(x)+"\n")
ff.close()
