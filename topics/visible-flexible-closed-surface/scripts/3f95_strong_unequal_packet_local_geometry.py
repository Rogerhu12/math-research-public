"""A union-knot certificate for the all-phase geometry of larger literal position responses."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import numpy as np
from scipy.sparse import csr_matrix
HERE=Path(__file__).resolve().parent
def load(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
G=load('3f95_strong_unequal_packet_child_gram');N=G.N;J=N.J
KEY=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def extraction(knots,edges,d):
    k=5-d;t=knots[d:-d] if d else knots
    inv=N.S.invert(k);ix=[];iy=[];val=[]
    for j,(a,b) in enumerate(zip(edges,edges[1:])):
        if b<=t[0] or a>=t[-1]:continue
        if any(a<z<b for z in t):raise ValueError('interior knot')
        at=[]
        for i in range(k+1):
            start,v=J.local_basis(t,a+(b-a)*Q(i,k),k)
            at.append(dict(zip(range(start,start+k+1),v)))
        ids=sorted(set.union(*(set(row) for row in at)))
        for i,row in enumerate(inv):
            w=[sum(s*d.get(h,0) for s,d in zip(row,at)) for h in ids]
            if min(w)<0 or sum(w)!=1:raise ArithmeticError('Bezier partition')
            for h,v in zip(ids,w):
                if v:ix.append((k+1)*j+i);iy.append(h);val.append(float(v))
    return csr_matrix((val,(ix,iy)),shape=((k+1)*(len(edges)-1),len(t)-k-1))

def cover(c,m,tx,ty,xe,ye,nodes):
    ox={i:extraction(tx,xe,i) for i in range(3)};oy={i:extraction(ty,ye,i) for i in range(3)}
    scores=np.empty((6,len(xe)-1,len(ye)-1,3));tt=J.phase_nodes(nodes,m).T
    factor=1-Q(m*m,2*nodes*nodes);ff=float(factor)
    if factor<=0:raise ValueError('temporal Bernstein')
    for j,(a,b) in enumerate(KEY):
        net,coarse=J.derivative_controls(c,tx,ty,a,b)
        if np.max(abs(net))>10 or m>12:raise ValueError('floating error budget')
        hx,hy=6-a,6-b
        for i in range(len(xe)-1):
            pre=(ox[a][hx*i:hx*i+hx]@net.reshape(net.shape[0],-1)).reshape(hx,net.shape[1],2*m+1,3)
            v=(oy[b]@pre.swapaxes(0,1).reshape(net.shape[1],-1)).reshape(len(ye)-1,hy,hx,2*m+1,3)
            v=v.transpose(0,1,2,4,3)
            # Directed control midpoint error is <=1e-12. Two convex sums
            # and <=25 time products at magnitude <=10 are covered by 1e-9.
            cheap=np.max(np.sum(abs(v),axis=-1),axis=(1,2))
            if a+b==2:
                sampled=np.max(abs(v@tt),axis=(1,2,4))
                cheap=np.minimum(cheap,(sampled+1e-9)/ff)
            scores[j,i]=np.minimum(coarse,np.nextafter(cheap+1.1e-9,np.inf))
    return scores

def run(o):
    ids,fields,_,_=G.inputs(o.files)
    ns=N.native();base=N.proof();lo=lambda k:Q(base['directed'][k][0],N.P.D);hi=lambda k:Q(base['directed'][k][1],N.P.D)
    x=set([Q(0),N.A,N.FL,N.END]);y=set([-Q('.04'),Q('.04')]);ranges=[]
    for lr,hr,box in ns['boxes']:
        l,r=N.FL+N.L*lr,N.FL+N.L*hr;x.update((l,r));ranges.append((l,r,box[0][1]))
    for c,m,tx,ty in fields:
        x.update(tx);y.update(ty)
        if not (0 < tx[0] < tx[-1]<N.A and max(map(abs,ty))<=Q('.04')):raise ValueError('boundary')
        for i,j in np.argwhere(np.any(c!=0,axis=(2,3))):
            if not(tx[i+3]>=Q('.1109999') or ty[j+9]<=Q('.00465') or ty[j+3]>=Q('.00505')):raise ValueError('held control')
    x=sorted(x);y=sorted(y)
    v=np.zeros((6,len(x)-1,len(y)-1,3))
    for field in fields:
        v=np.nextafter(v+cover(*field,x,y,o.phase),np.inf)
    K=Q('8.951');support=Q('.1139403454');detmin=Q(1);pos=Q(0);loss=Q(0)
    k_site=None;d_site=None
    s0=Q('.9995')
    if min(1,(1-ns['dx'])**2)-ns['dx']*ns['dy']<=s0*s0:raise ValueError('native rank')
    for j,(l,r) in enumerate(zip(x,x[1:])):
        a=Q(1) if r<=N.FL else Q(0) if l>=N.END else next(hi for m,n,hi in ranges if m<=l and r<=n)
        s1=ns['a1'] if l>=N.FL and r<=N.END else Q(0)
        hxx=ns['xxx']+ns['a2']*(ns['y1']+ns['z1'])+s1*s1*(ns['y2']+ns['z2'])
        hxy=ns['xxy']+s1*(ns['cy']+ns['cz'])
        hyy=s1*ns['qyy']+2*(4*ns['b']*ns['slope']+ns['lam']*a*ns['curl'])
        H0=max(hxx,hyy)+hxy
        # Native angular turning is a * theta * p_y times its phase cosine.
        ky=a*ns['curl']+ns['nx']*s1*ns['qyy']+4*ns['b']*ns['slope']*ns['dy']*ns['nx']
        kxx=ns['kxx'] if s1 else Q(0);kxy=ns['kxy'] if s1 else Q(0)
        kb=(kxx+ky+N.S.maxq(N.I((kxx-ky)**2+4*kxy*kxy).sqrt()))/2
        for k,(u,w) in enumerate(zip(y,y[1:])):
            p,vv,uu,xx,xy,yy=[list(map(Q.from_float,z)) for z in v[:,j,k]]
            c0=sum(p);eps=sum(vv)+sum(uu);ss=s0-eps;dn=2*eps/s0
            if ss<0:raise ValueError('lost graph rank')
            kval=kb*(1+eps/ss)**2+(dn*H0+max(sum(xx),sum(yy))+sum(xy))/ss**2
            if kval>K:K=kval;k_site=[j,k,float(l),float(u),float(a)]
            det=(1-ns['dx']-vv[0])*(ns['co']-uu[1])-(ns['dy']+uu[0])*(s1*ns['y1']+vv[1])
            if det<=0:raise ValueError('nonpositive projected Jacobian')
            detmin=min(detmin,det)
            sx=((s1*ns['z1']+vv[2])*(ns['lam']+uu[1])+(ns['lam']*a*N.T+uu[2])*(s1*ns['y1']+vv[1]))/det
            sy=(ns['lam']*a*N.T+uu[2]+sx*(ns['dy']+uu[0]))/(ns['co']-uu[1])
            val=(1-sx*sx-sy*sy)*(Q('.11394034610710')-hi('height')-p[2])-(r+s1*ns['U']+p[0])*sx-(Q('.04')+p[1])*sy
            if val<support:support=val;d_site=[j,k,float(l),float(u)]
            pos=max(pos,c0);loss=max(loss,p[2]+(hi('nx')+hi('ny'))*(p[0]+p[1]))
    diameter=hi('D')+2*pos;volume=lo('volume_difference')-2*Q('.86')*Q('.082')*loss
    if N.END+ns['a1']*ns['U']+pos>=N.A or pos>=Q('.001'):raise ValueError('graph support')
    values=dict(K=K,support=support,det=detmin,D=diameter,reach=N.RAD,reach_ratio=N.RAD/diameter,held_ratio=lo('held')/diameter,H_ratio=N.GRIP/diameter,volume=volume)
    passed=(K*N.RAD<1 and support>N.RAD and N.RAD>diameter/10 and lo('held')>diameter/20 and N.GRIP>diameter/5 and volume>0)
    return dict(fields=ids,seed=G.F,source=J.filehash(__file__),values={k:float(w) for k,w in values.items()},
                directed={k:[N.I(w).l,N.I(w).h] for k,w in values.items()},units=N.P.D,grid=[len(x)-1,len(y)-1],K_site=k_site,support_site=d_site,passed=passed)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');p.add_argument('--phase',type=int,default=24)
    o=p.parse_args();r=run(o);print(json.dumps(r),flush=True);raise SystemExit(int(not r['passed']))
