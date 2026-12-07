"""Recover only the actual witness paths of the new concave shoulder, in directed arithmetic."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
import numpy as np
from flint import arb
import directed as d
import rangegate as rg
import highproof as hp
import last
q=d.q
R=q(F(1997,1000));r=q(F(499,500));h=q(F(8,25));S=q(F(98,25));b=R-r
CZ=d.CZ;rr=q(F(98884,100000));delta=q(F(2,10**18));xi=d.nonnegative_root(q(F(999999,1000001)))
out=Path('out')
def dump(name,data):(out/name).write_text(json.dumps(data,indent=1))
def zip_union(a,b):return [x.union(y) for x,y in zip(a,b)]
def sphere(p):
    x,z=p
    y=(S**2-x**2-(z-CZ)**2).sqrt()
    if not y>0:raise ArithmeticError('sphere point undefined')
    n=[x/S,y/S,(z-CZ)/S];return d.add([x,y,z],d.scale(r,n))
class Replay:
    def __init__(self,M,n,g):
        self.M,self.n,self.grid=M,n,g
        self.xz_o=[q(0),CZ]
    @lru_cache(None)
    def station(self,i):
        M=self.M;j,f=M.nearest_label(33.088*i/self.n)
        c,t=M.loc(j,f);l=sum(M.lengths[:j],q(0))+q(f)*M.lengths[j]
        N=[t[1],-t[0]];z=c[1]-CZ;m=c[0]*N[0]+z*N[1]+b;k=c[0]*t[0]+z*t[1]
        pi=arb.pi()/2
        def rad(v):return h*h+R*R+k*k+m*m+2*R*(h*v.sin()-m*v.cos())-S*S
        if not(rad(q(0))<0 and m>0):raise ArithmeticError('contact starts outside')
        at_end=rad(pi);plane=at_end<0;bridge=not(plane or at_end>0)
        if plane:v=pi
        else:
            roots=[]
            for lower in (True,False):
                lo=F(0);hi=F(1)
                for _ in range(43):
                    mid=(lo+hi)/2;val=rad(q(mid)*pi)
                    if (val.upper()<0 if lower else val.lower()<=0):lo=mid
                    else:hi=mid
                roots.append(q(lo if lower else hi)*pi)
            v=d.bnd(*roots)
        g=lambda w:d.add(c,d.scale(w,N))
        P=g(b-R*v.cos());Q=g(-r);end=P.copy()
        # The limiting flat underside ends at the sphere's own horizontal circle.
        if plane or bridge:
            full=g(b);delta0=d.diff(full,self.xz_o)
            radius=d.nonnegative_root(S*S-(h+R)**2)
            endp=d.add(self.xz_o,d.scale(radius/d.nonnegative_root(d.length2(delta0)),delta0))
            end=endp if plane else zip_union(end,endp)
        height=h+R*v.sin();N0=[v.cos()*N[0],-v.sin(),v.cos()*N[1]]
        NS=[end[0]/S,height/S,(end[1]-CZ)/S]
        dot=sum(x*y for x,y in zip(N0,NS));phi=dot.acos()
        ef=d.scale(1/phi.sin(),d.diff(NS,d.scale(dot,N0)))
        return dict(c=c,n=N,p=P,Q=Q,end=end,height=height,v=v,n0=N0,ns=NS,ef=ef,phi=phi,l=l,j=j,f=str(f),certain_plane=plane,maybe_plane=bridge)
    def point(self,key):
        st,i,f=key;i=int(i)
        if st=='sphere-interior':
            p=[F(float(x)) for x in self.grid[i]]
            if not last.roof_ok(p):raise ArithmeticError(('cannot certify interior spherical foot',i))
            return sphere([q(x) for x in p])
        t=self.station(i);f=q(F(float(f)))
        c,N,p,end,v=t['c'],t['n'],t['p'],t['end'],t['v']
        def pack(H,y):return [H[0],y,H[1]]
        if st=='wall':return pack(c,f)
        if st=='side':
            v=v*f;return pack(d.add(c,d.scale(b*(1-v.cos()),N)), h+b*v.sin())
        if st=='arc':
            P=pack(end,t['height']);a=f*t['phi']
            return d.add(P,d.scale(r,d.add(d.scale(a.cos(),t['n0']),d.scale(a.sin(),t['ef']))))
        if st=='plane':
            flat=pack(d.add(p,d.scale(f,d.diff(end,p))),h+R-r)
            curved=d.add(pack(end,t['height']),d.scale(r,t['n0']))
            if t['certain_plane']:return flat
            return zip_union(flat,curved) if t['maybe_plane'] else curved
        if st=='sphere-normal-strip':return sphere(d.add(t['Q'],d.scale(f,d.diff(p,t['Q']))))
        if st=='sphere-outer-strip':return sphere(d.add(p,d.scale(f,d.diff(end,p))))
        raise ValueError(st)
    def price(self,key):
        st,i,f=key;t=self.station(int(i))
        if st=='wall':
            if abs(float(f)-.3)>1e-10:raise ValueError('unexpected hard station')
            return t['l'],q(0),q(0)
        if st!='side':raise ValueError(('unexpected receiver',st))
        a=q(F(1,4));v=t['v']*q(F(float(f)));ell=h-q(F(3,10))+b*v
        rt=(2*(S+r)-2*delta)/10;U=ell/(1-delta/rr)/xi
        dy=h+b*v.sin()-q(F(3,10));dx=b*(1-v.cos())
        lo=xi*(d.nonnegative_root(dy*dy+dx*dx)-delta)
        c=xi*(d.nonnegative_root((a+dy)**2+dx**2)-delta)
        den=2*(a/rt).sinh()*(lo/rt).sinh()
        sh=d.nonnegative_root((((a+U)/rt).cosh()-(c/rt).cosh())/den)
        if sh<1:
            ang=2*sh.asin()
            if ang.upper()<arb.pi()/2:
                E=rt*(ang.cos()-(ang+U/rt).cos()) if ang+U/rt<arb.pi()/2 else rt*ang.cos()+(U-rt*(arb.pi()/2-ang)).max(q(0))
                return t['l'],U,E
        return t['l'],U,U
def main():
    out.mkdir(exist_ok=True);obj=d.Longitude(F(261125,262144));last.mesh(obj)
    prices={};rec={}
    for n in (384,648):
        D=np.load('new-curved-crown-graph-'+str(n)+'.npz')
        data=json.loads(Path('new-curved-crown-graph-'+str(n)+'.json').read_text())
        A=Replay(obj,n,D['grid']);used={}
        for orig,(_,path) in data.items():
            key=repr(path['labels'])
            if key in used:continue
            st=f'{n}-{orig}';used[key]=st
            ray=[A.point(k) for k in path['labels']]
            true1=A.point(path['a_material']);true2=A.point(path['b_material'])
            raw=[true1,*ray,true2];edges=[]
            for v,w in zip(raw,raw[1:]):
                ch=d.nonnegative_root(d.length2(d.diff(v,w)))+2*delta
                if not ch<2*rr:raise ArithmeticError('BLW radius exceeded')
                edges.append(2*rr*(ch/(2*rr)).asin())
            lp,U,E=A.price(path['a_material']);lq,V,F1=A.price(path['b_material'])
            L=sum(edges,q(0))/xi
            prices[st]=lp,lq,L+U+V,L+E+F1
            rec[st]=dict(n=n,src=orig,lp=str(lp),lq=str(lq),length=str(L*xi),extensions=list(map(str,[U,V])),
                hinges=list(map(str,[E,F1])),bare_to_bare=str(L+U+V),two_cut_cost=str(L+E+F1),
                labels=path['labels'],receivers=[path['a_material'],path['b_material']],
                actual_points=[[str(v) for v in x] for x in raw],true_Blw_edges=[str(v) for v in edges])
        print('REBUILT_CURVED_SHOULDER_NEW_PATHS',n,len(used),flush=True)
    dump('all-new-directed-raw-and-projected-paths.json',rec)
    phases=list(map(F,['.76','.78','.80','.815','.817','.820','.830','.84','.86','.88','.90','.92','.94']))
    table={};active=set()
    for l in phases:
        term=d.Longitude(l);a={k:[rg.lo(hp.position_price(term,p,q1)-x) for x in (u,v)] for k,(p,q1,u,v) in prices.items()}
        k=max(a,key=lambda k:a[k][0]);j=max(a,key=lambda k:a[k][1]);table[str(l)]=a;active.add(k)
        print('CROWN_DIRECT_COMPARE_TWO_HARD_WALL_LABELS',str(l),k,a[k][0],j,a[j][1],flush=True)
    dump('true-fixed-terminal-prices.json',table)
    leaf=[]
    def cell(a,b):
        try:
            term=d.Longitude(d.bnd(q(a),q(b)))
            vals={k:rg.lo(hp.position_price(term,prices[k][0],prices[k][1])-prices[k][2]) for k in active}
            top=max(vals,key=vals.get)
            if vals[top]>0:
                leaf.append([str(a),str(b),top,vals[top]]);return True
        except (OverflowError,ValueError,ArithmeticError,ZeroDivisionError):pass
        if b-a<F(1,50000):return False
        c=(a+b)/2
        return cell(a,c) and cell(c,b)
    spans=[]
    for a,b1 in zip(phases,phases[1:]):
        if min(max(z[0] for z in table[str(f)].values()) for f in (a,b1))>0:
            spans.append([str(a),str(b1),cell(a,b1)])
    dump('complete-parameter-intervals-from-two-hard-wall-labels.json',dict(spans=spans,leaf=leaf))
    print('CURVED_CROWN_CERTIFIED_CONTINUOUS_INTERVALS',len(leaf),spans,flush=True)
if __name__=='__main__':main()
