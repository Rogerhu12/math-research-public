"""Eliminate two arbitrary tangent vectors at a strong pair, then compare an actual material geodesic."""
from fractions import Fraction as Q
from pathlib import Path
import json,math,sys
from bay import ar,arb,r,interval,root,low,up
def sq(x):
    m=abs(x);a=m.lower();b=m.upper()
    return (a*a if a>0 else arb(0)).union(b*b)
def pos(x):
    a=x.lower();b=x.upper()
    if b<=0:return arb(0)
    return (a if a>0 else arb(0)).union(b)
def lt(a,b):return bool(a<b)
ETA=[ar(Q(i,32)) for i in range(33)]
cost=[2*r*(root(1-e*e)-e*e.acos()) for e in ETA]
class Pair:
    def __init__(self,box):
        a,b,e,f,g,h=box;p=interval(a,b);q=interval(e,f);c=interval(g,h)
        self.S=sq(p-q)+2*p*q*(1-c);self.M=sq(p-q)/4+p*q*(1+c)/2
        self.C=1+sq(self.M-self.S/12)+sq(p*p-q*q)/12+2*self.M
        self.bare=self.C-self.S/6
        self.b=root(self.S*self.bare);self.length=root(self.S)*(1+self.M+self.S/12)
        self.u=[1+2*(p*q*c-p*p)/(3*(1+p*p)),-1+2*(q*q-p*q*c)/(3*(1+q*q))]
        ss=root(1-sq(c))
        self.v=[2*p*q*ss/(3*(1+p*p)),2*p*q*ss/(3*(1+q*q))]
    def dual(self,d,pr):
        if not (d.is_finite() and self.length.is_finite()):return False
        for i in (0,32,24,16,28,20,12,30,26,22,18,14,10,8,4,31,29,27,25,23,21,19,17,15,13,11,9,7,6,5,3,2,1):
            e=ETA[i]
            if d-r*sum(sq(pos(a-e)) for a in pr)/2-cost[i]>e*self.length:return True
        return False
    def check(self):
        if self.S.upper()<ar(Q(1,64)):return 'small_material_distance'
        if self.b>3*r:return 'outside_all_tangent_extension_ranges'
        if self.bare*self.bare*(1-3*self.b/(8*r))>4*r*r*(1+self.M) and self.b.upper()<3*r:return 'scalar_positive_turn_cost'
        if self.dual(self.b,[arb(1),arb(1)]):return 'isotropic_distance_dual'
        for j in range(12):
            y=interval(Q(j,12),Q(j+1,12));sl=root(1-sq(y))
            d2=self.C+self.S/6-self.S*sq(y)/3;d=root(self.S*d2)
            if d>3*r:continue
            if not d2>0:return None
            proj=[root(1-self.S*sq(pos(abs(u)*y-v*sl))/d2) for u,v in zip(self.u,self.v)]
            if not self.dual(d,proj):return None
        return 'two_real_tangent_planes'
def main(out):
    out.mkdir(exist_ok=True,parents=True);new=(Q('.865766'),Q('1.4'));answers=[]
    for label,Y,C in [('added_to_known',(Q(0),new[0]),(Q(-1),Q(1))),('added_to_added',new,(Q('.97'),Q(1)))]:
        axes=(new,Y,C);queue=[(tuple(a for pair in axes for a in pair),0)];counts={};volume=Q(0)
        total=math.prod(b-a for a,b in axes);leaves=[];tested=0;complete=[]
        while queue:
            box,n=queue.pop();tested+=1
            if n>=26 or tested>=45000:
                leaves.append([*map(str,box),n]);continue
            tag=Pair(box).check()
            if tag:
                counts[tag]=counts.get(tag,0)+1
                volume+=math.prod(box[j+1]-box[j] for j in (0,2,4))
                complete.append([*map(str,box),tag]);continue
            j=2*max(range(3),key=lambda k:(box[2*k+1]-box[2*k])/(axes[k][1]-axes[k][0]))
            m=(box[j]+box[j+1])/2;l=list(box);l[j+1]=m;h=list(box);h[j]=m
            queue.append((tuple(l),n+1));queue.append((tuple(h),n+1))
        row=dict(pair=label,tested=tested,covered_volume=str(volume/total),undecided=len(leaves),counts=counts)
        print('ENTIRE_WING_TANGENT_GATE',json.dumps(row),flush=True);answers.append(row)
        (out/(label+'-exact-cells.json')).write_text(json.dumps(dict(accepted=complete,undecided=leaves)))
        (out/'complete-dual-summary.json').write_text(json.dumps(answers))
if __name__=='__main__':main(Path(sys.argv[1]))
