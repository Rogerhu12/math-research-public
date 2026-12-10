"""Condition the two complete physical endpoint covariances at both R623 witness corners."""
import json,hashlib
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from material_terminal_complete_angular_sweep import combine_port
from material_terminal_matched_source_merge import physical_budgets
from material_terminal_merge_backward import inertia,solve
from material_terminal_selected_interface_gram import EPS
from material_terminal_complete_angular_sweep import radial_weights
from r633_actual_two_regular_cap_responses import norm_combinations
D=np.longdouble;UP=D("1.000001");SM=D('1e-180')
def corner(L,H,sgn,sign):
    li=[0,1,4,5,2,3];ui=[0,1,2,3,0,0];v=np.array([1,1,-1,-1,0,0]);vv=np.outer(v,v)
    def ent(d,k):return d[k+'0'].astype(D)+d[k+'1'].astype(D)
    P=ent(L,'P')[np.ix_(li,li)]-vv*ent(H,'P')[np.ix_(ui,ui)]
    Y=ent(L,'Y')[li]-(sgn*v)[:,None]*ent(H,'Y')[ui]
    GG=L['gram'].astype(D)
    P[4:,4:]-=D(6)/35*GG
    ep=L['errors'][li].astype(D)+abs(v)*H['errors'][ui].astype(D)
    ep[:4]+=2*np.array(list(map(float,physical_budgets())),dtype=D)
    ez1=(D('5.73401e-7')+D('1.648946e-8'))/35
    ez3=(D('5.47765e-7')+D('1.557460e-8'))/35
    ez13=(D('5.60167e-7')+D('1.601156e-8'))/35+D('1e-16')
    ep[4:]+=np.array([ez1,ez3])+D('2.1e-6')/35+D('1.001e-10')
    P[4,5]+=sign*ez13
    P[5,4]+=sign*ez13
    ey=L['errors'][6:].astype(D)+H['errors'][4:].astype(D)+L['rowRadius'].astype(D)+H['rowRadius'].astype(D)
    ly=abs(L['Y0'][li])+abs(L['Y1'][li]);hy=abs(v[:,None])*(abs(H['Y0'][ui])+abs(H['Y1'][ui]))
    py=D('3e-15')*(ly+hy)+SM;ep+=py.sum(axis=1);ey+=py.sum(axis=0)
    pl=abs(L['P0'][np.ix_(li,li)])+abs(L['P1'][np.ix_(li,li)])
    ph=abs(vv)*(abs(H['P0'][np.ix_(ui,ui)])+abs(H['P1'][np.ix_(ui,ui)]))
    ep+=D('3e-15')*(pl+ph).sum(axis=1);ep[4:]+=D('3e-15')*abs(GG).sum(axis=1)
    P[np.diag_indices(6)]-=ep*D('1.00000002')
    p=np.asarray(P,float);p[np.diag_indices(6)]=np.nextafter(p.diagonal()-3e-15*(abs(p).sum(axis=1)+np.asarray(ep,float))-1e-170,-np.inf)
    if not np.array_equal(p,p.T):raise ValueError('asymmetry')
    rat=[[F(float(x)) for x in r] for r in p]
    ng=inertia(rat);ng4=inertia([r[:4] for r in rat[:4]])
    if ng!=1 or ng4!=1 or 8773825+int(L['negative'])-int(H['negative'])+ng-2!=8773827:
        raise ValueError("incorrect physical pivot or full directed inertia")
    inv=np.array(solve(rat,[[F(i==j) for j in range(6)] for i in range(6)]),dtype=float)
    y=np.array(Y,float);center=np.sum(y*(inv@y),axis=0);size=abs(y).T@(abs(inv)@abs(y).sum(axis=1))
    diag=center+ey*UP+2.1e-13*size+SM
    n=3*np.arange(355)
    ans=[]
    for b in (0.,.0009,.00225,.005):
        row=[]
        for j in (0,1,2):
            k=3*len(ans)+j
            w=np.where(n,.5,1.)*n**(2*j)*np.cosh(2*n*b)
            d=np.dot(w,diag)
            num=d-L['fourier'][k,0]+H['fourier'][k,0]+L['ferr'][k]+H['ferr'][k]+3e-15*(abs(d)+abs(L['fourier'][k,0])+abs(H['fourier'][k,0]))+2e-13*(w@abs(diag))+SM
            if num<=0:raise ValueError('failure of mean-square enclosure')
            row.append(D(num)*UP/(2*EPS**2))
        ans.append(row)
    return np.array(ans)

def element(root,e,graph,source,gauge):
    """Return the 12 mean covariance roots at the cut and the two real interior observations."""
    sides=[]
    for s in (-1,1):
        files=list(root.rglob(f'graph-{s}-{e}.npz'))
        if len(files)!=1:raise ValueError((e,s,files))
        with np.load(files[0],allow_pickle=False) as f:
            sides.append(dict(f))
    L,H=sides
    nodes=graph[e:e+2]
    if any(not np.array_equal(q['nodes'],nodes) for q in sides):raise ValueError('incorrect physical node pair')
    if abs(float(L['width'])-(nodes[1]-nodes[0]))>1e-15:raise ValueError('wrong material width')
    roots=[];shifts=[]
    keys=('P0','P1','Y0','Y1','fourier','ferr','rowRadius','errors','field','negative')
    for j in range(7):
        l,h=[{**{key:q[key+str(j)] for key in keys},'gram':q['gram']} for q in sides]
        t=[corner(l,h,s,u) for s in (-1,1) for u in (-1,1)]
        roots.append(np.sqrt(np.maximum(t[0],t[1])+np.maximum(t[2],t[3]))*UP)
        margin=D('.49')*(min(D('1.3e-9')-D('3e-10')-D(l['field']),D('1.003e-7')-D('9e-8')-D(h['field']))-D('3e-11'))
        shift=(margin-D('.49')*D('4.79154e-10')-D('2.253431e-10')-D('4e-15'))*(1-D('1e-8'))
        if shift<=0:raise ValueError(('source reserve',e,j))
        shifts.append(shift)
    n=3*np.arange(355,dtype=D)
    ordinary=np.sqrt(np.array([[(n**(2*k)*np.cosh(2*n*b)/np.sqrt(1+n*n)).max() for k in range(3)] for b in (0,.0009,.00225,.005)]))*UP
    samples=np.asarray([norm_combinations([source,gauge],r,ordinary,shift,D('4.79154e-10')) for r,shift in zip(roots,shifts)])
    # The source and gauge prices use distinct certified rows. Interpolate only the P6 projection.
    beta=18*(1+1/D('.065'))/D('.0998')
    zero=np.sqrt(beta)*(source+gauge/np.sqrt(min(shifts)))*UP
    ws,rw=INTERPOLATION
    full=ws@samples[:,0,:2]+np.sqrt(D(L['width'])*rw[:,None])*np.array([1,1062])*zero
    return samples[[0,6]],np.max(full,axis=0)*UP+SM,float(min(shifts))


INTERPOLATION=tuple(np.asarray(a,dtype=D) for a in radial_weights())

