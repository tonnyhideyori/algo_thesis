import os,sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(root)
from markov_og import Markov
from game.snake_ladder import Snakes

import ast
lists=[]
avg=[]
with open(os.path.join(root,"results","list_random_ladders_snakes_fixed5.txt"),"r") as fil:
    for f in fil:
        x=ast.literal_eval(f.strip())
        lists.append(x)
for l in lists:
    #snake=Snakes(0,0)
    markov=Markov(6,100)
    trans=markov.transition_matrix1()
    sl=markov.snake_ladder(trans,l)
    result=markov.fundamental_form(trans)
    avg.append(result)
with open(os.path.join(root,"results","avg_random_ladders_snakes_fixed5.txt"),"w") as fp:
    for av in avg:
        fp.write(str(av)+"\n")