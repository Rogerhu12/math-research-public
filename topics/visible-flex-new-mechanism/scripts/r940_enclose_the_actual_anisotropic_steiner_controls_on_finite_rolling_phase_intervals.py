"""Directed core area, total mean and two signed Steiner controls on finite phase intervals."""
import json,math,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from flint import arb,ctx
from r940_enclose_the_literal_entropy_core_area_parameters_and_mean_widths_by_polar_polyhedra import (
    ar,enc,norm,dot,pfaces,outer_plane,dual,normal_bank,rounded,Q,EPS,
    Directed,Boundary,material_sites,load_single)
from scipy.optimize import linprog


def front(d,s):
    g,t=d.at(s);t+=arb(0,ar('.000021'))
    return [g[0]-ar('.955')*t.sin(),g[1]+ar('.955')*t.cos()]


def transverse(d,segments,lo='-5.92',hi='5.18'):
    lo=ar(str(lo))+ar('.00009');hi=ar(str(hi))-ar('.00009')
    grid=np.unique(np.array([rounded(front(d,lo+(hi-lo)*i/segments)) for i in range(segments+1)]),axis=0)
    v=grid[ConvexHull(grid).vertices]
    center=np.rint(v.mean(axis=0)).astype(int)
    # A floating incenter proposal is certified against every actual facet below.
    eq=ConvexHull(v/Q).equations
    lp=linprog([0,0,-1],A_ub=np.c_[eq[:,:2],np.ones(len(eq))],b_ub=-eq[:,2],bounds=[(None,None)]*3,method='highs')
    assert lp.success
    center=np.rint(Q*lp.x[:2]).astype(int)
    err=enc(EPS)+(hi-lo)/(2*segments)+ar('.0004')
    lower=[];upper=[]
    for a,b in zip(v,np.roll(v,-1,axis=0)):
        dx,dz=map(int,b-a);n=(dz,0,-dx);k=dz*int(a[0])-dx*int(a[1])
        mid=dz*int(center[0])-dx*int(center[1]);ln=arb(dx*dx+dz*dz).sqrt()
        assert arb(k-mid)/(Q*ln)>ar('.2')
        lower.append((n,F(996*k+4*mid,1000*Q)))
        upper.append(outer_plane(n,arb(k)/Q+err*ln))
    # The inner face margin >.0008 exceeds position and 2nu gauge costs (diam<15).
    assert ar('.0008')-enc(EPS)>ar('.000002')*15
    return lower,upper


def axes(t,knots):
    j=min(len(knots)-2,math.floor(t*(len(knots)-1)));s=enc(t*(len(knots)-1)-j)
    return [(ar(str(knots[j][i])).log()*(1-s)+ar(str(knots[j+1][i])).log()*s).exp() for i in range(2)]


def pieces(d,sites,cy,bank,dom,knots,return_planes=False):
    a,b=map(F,dom);mid=(a+b)/2;ph=enc(F('.86')*(1-mid))
    ts=[a,b]+[F(i,len(knots)-1) for i in range(len(knots)) if a<F(i,len(knots)-1)<b]
    hh=np.array([axes(t,knots) for t in ts],dtype=object)
    lo=[min(k.lower() for k in hh[:,i]) for i in range(2)]
    hi=[max(k.upper() for k in hh[:,i]) for i in range(2)]
    dlo=min(lo);err=(enc(EPS)+enc(F('5.25')*F('.86')*(b-a)/2)).upper()
    margin=(err/dlo+ar('.002')).upper()
    assert margin<ar('.4')
    P=[]
    for x,y in sites:
        s=x*ph.cos()-y*ph.sin();v=front(d,s);P.append(rounded([v[0],x*ph.sin()+y*ph.cos(),v[1]]))
    P=np.array(P,dtype=int);win=P[np.argmax(P@bank.T,axis=0)]
    unit=bank/np.linalg.norm(bank,axis=1)[:,None]
    dlow=np.array([float(lo[0]),float(lo[1]),float(lo[0])])
    e=unit*(dlow**2)/np.linalg.norm(unit*dlow,axis=1)[:,None]
    G=np.rint(win+Q*(1-float(margin))*e).astype(int)
    for row,center in zip(G,win):
        delta=norm([arb(int(i))/(Q*a) for i,a in zip(row-center,[lo[0],lo[1],lo[0]])])+err/dlo
        assert delta**2/2+ar('.0000041')<ar('.5')-ar('.000002')
    smin=F('3.77')+F('5.4')*F('.86')*a;smax=F('3.77')+F('5.4')*F('.86')*b
    O=[F('.67'),F(0),F('.91')]
    sph=np.rint(Q*(np.array(list(map(float,O)))+(float(smin)-.001)*unit)).astype(int)
    for v in sph:
        assert sum((F(int(z),Q)-o)**2 for z,o in zip(v,O))<(smin-F('.0005'))**2
    lower=cy[0]+pfaces(sph)+pfaces(np.vstack((P,G)));upper=list(cy[1])
    for n,c in zip(bank,win):
        n=tuple(map(int,n));ln=arb(dot(n,n)).sqrt()
        upper.append(outer_plane(n,enc(dot(n,O))+enc(smax)*ln))
        ell=(hi[0]**2*(n[0]**2+n[2]**2)+hi[1]**2*n[1]**2).sqrt()
        upper.append(outer_plane(n,arb(dot(n,list(map(int,c))))/Q+err*ln+ell))
    if return_planes:
        return lower,upper
    result=[]
    for side,planes in [('lo',lower),('hi',upper)]:
        A,M=dual(planes,side,True,262144,F('.0001'))
        M-=4*arb.pi()*ar('.9')
        A-=ar('1.8')*M+4*arb.pi()*ar('.9')**2
        result.append((A,M))
    return result


def interval(lo,hi):
    return lo.union(hi)


def main():
    ctx.prec=176
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    d=Directed(Boundary(ws[pg['waist']],pg).waist);sites=material_sites(geo)
    cy=transverse(d,q['transverse']);bank=normal_bank(q['directions'])
    pi=arb.pi();rows=[];delta=ar(str(q['parallel']))
    for i,bounds in enumerate(q['domains']):
        (al,ml),(ah,mh)=pieces(d,sites,cy,bank,bounds,q['knots'])
        assert al<ah and ml<mh
        A=interval(al,ah);M=interval(ml,mh);E=M*M-4*pi*A
        assert E>0
        if not i:
            e0=E;m0=M
            sc=arb(1);R=ar('.955')+delta
        else:
            sc=(e0/E).sqrt()
            R=ar('.955')+delta+(m0-sc*M)/(4*pi)
        def ab(x):return [float(x.lower()),float(x.upper())]
        rec={'t':bounds,'Alohi':[str(al),str(ah)],'Mlohi':[str(ml),str(mh)],'E':str(E),
             'scale':str(sc),'R':str(R),'scale_display':ab(sc),'R_display':ab(R)}
        rows.append(rec);print('TWO TRUE BODIES',json.dumps(rec),flush=True)
        (out/'directed-anisotropic-core-and-physical-Steiner-radii.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':main()
