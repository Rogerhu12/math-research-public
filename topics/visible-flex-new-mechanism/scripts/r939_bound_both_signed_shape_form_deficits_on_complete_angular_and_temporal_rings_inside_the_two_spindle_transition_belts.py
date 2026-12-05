"""Enclose the derivatives of both signed shape-form deficits on each correlated mixed box."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import sys

import numpy as np
from flint import arb,ctx
import r939_enclose_the_true_spindle_transition_near_its_extrema_in_a_moving_orthonormal_cap_frame_with_bernstein_difference_gradients as local

mixed=local.mixed;a=local.a;av=local.av;vec=local.vec;rim=local.rim;Jet=local.Jet;zero=arb(0)


def dot(x,y):return sum(v*w for v,w in zip(x,y))


def jvec(val,grad):
    return vec(Jet(v,[g[i] for g in grad]) for i,v in enumerate(val))


def zvec(val):return vec(Jet(x) for x in val)


def scale(v,y):return vec(q*y for q in v)


def project(frame,v):return vec(dot(row,v) for row in frame)


def powerplus(x,n):
    # Only powers n>=2 occur, so the first derivative extends through zero.
    if x.v<0:return Jet(0)
    h=x.v if x.v>0 else zero.union(x.v.upper())
    return Jet(h**n,x.d*(n*h**(n-1)))


def correction(row,b,t,s,u):
    t=Jet(t,(arb(1),zero,zero));s=Jet(s,(zero,arb(1),zero));u=Jet(u,(zero,zero,arb(1)))
    st,ut,tt,ws,wu,wt,ls,lu=map(lambda x:av(a.frac(x)),row[:8])
    ds=s-st;ang=u-ut;si=ang.sin();co=ang.cos()
    ct=powerplus(1-(t-tt)*(t-tt)/(wt*wt),4)
    z=1-ds*ds/(ws*ws)-2*(1-co)/(wu*wu)
    q=powerplus(z,4);qd=4*powerplus(z,3);qdd=12*powerplus(z,2)
    zs=-2*ds/(ws*ws);zu=-2*si/(wu*wu)
    qs=qd*zs;qu=qd*zu
    qss=qdd*zs*zs-2*qd/(ws*ws)
    qsu=qdd*zs*zu;quu=qdd*zu*zu-2*qd*co/(wu*wu)
    g=ds*ls+si*lu;gu=co*lu;h=g*g/2;hs=g*ls;hu=g*gu
    order=[hs*q+h*qs,hu*q+h*qu,ls*ls*q+2*hs*qs+h*qss,
           gu*ls*q+hs*qu+hu*qs+h*qsu,(gu*gu-g*si*lu)*q+2*hu*qu+h*quu]
    return [vec(v*ct*av(a.frac(b))*av(a.frac(d)) for d in row[8:11]) for v in order]


def moving_frame(jets,frame,P,Ps,S):
    # N' is determined by N' dot N = 0 and differentiating N dot E_i = 0.
    pjet=Jet(P,[zero,Ps,zero]);psjet=Jet(Ps,[zero,-P/S**2,zero])
    e1=jvec(jets[0][0],jets[0][1:])
    u=jvec(jets[1][0],jets[1][1:])
    e2=vec(w/pjet for w in u)
    n=frame[2];grad=[]
    for k in range(3):
        a1=dot(n,vec(q.d[k] for q in e1));a2=dot(n,vec(q.d[k] for q in e2))
        grad.append(-frame[0]*a1-frame[1]*a2)
    N=jvec(n,grad)
    b=[dot(N,jvec(jets[i][0],jets[i][1:])) for i in (2,3,4)]
    return [e1,e2,N],b,pjet,psjet


def build(J,D,frame,forms,P,Ps,S,inner,outer,theta,side,cor):
    # D consists of the position and five derivative differences as three-variable jets.
    w=(Jet(theta,(zero,-side/S,zero))-inner)/(outer-inner)
    dw=-side/(S*(outer-inner))
    g=w*w*w*(10-15*w+6*w*w)
    g1=30*w*w*(1-w)*(1-w)*dw
    g2=60*w*(1-w)*(1-2*w)*(dw**2)
    d0,ds,du,dss,dsu,duu=D
    E=[scale(ds,g)+scale(d0,g1),scale(du,g),scale(dss,g)+scale(ds,2*g1)+scale(d0,g2),
       scale(dsu,g)+scale(du,g1),scale(duu,g)]
    for item in cor:E=[x+y for x,y in zip(E,item)]
    ps,pu,ss,su,uu=E
    p=project(frame,ps);u=scale(project(frame,pu),1/P)
    p[0]=p[0]+1;u[1]=u[1]+1
    a=project(frame,ss);b=scale(project(frame,su-scale(pu,Ps/P)),1/P)
    c=scale(project(frame,uu+scale(ps,P*Ps)),1/(P*P))
    a[2]=a[2]+forms[0];b[2]=b[2]+forms[1]/P;c[2]=c[2]+forms[2]/(P*P)
    normal=np.cross(p,u)
    squared=dot(normal,normal)
    if not squared.v>0:return None
    normal=scale(normal,1/squared.sqrt())
    return [dot(p,p),dot(p,u),dot(u,u)],[dot(normal,h) for h in (a,b,c)]


class Data(local.Data):
    def setup(self,side,ep,ri,t,s,u):
        ta,tb=self.ts[ep:ep+2];sa,sb=self.ss[ri:ri+2];ct,qu,par=self.poses[(1+side)//2]
        index=self.lookup[ri]
        raw=[q[ep,:,index].copy() for q in self.raw];er=[q.copy() for q in self.er]
        co=np.array([int(v*a.Q) for v in ct[ep].flat],dtype=np.int64).reshape(4,3)
        raw[0][:,:,0,:,0]-=co[:,None,:];er[0][0,:,0]+=1
        patch=local.FourierPatch(raw,er,(ta,tb),(sa,sb),t,s,u)
        mid=lambda box:(box[0]+box[1])/2
        qt=local.restrict_rational(qu[ep],(t[0]-ta)/(tb-ta),(t[1]-ta)/(tb-ta))
        pr=local.restrict_rational(par[ep],(t[0]-ta)/(tb-ta),(t[1]-ta)/(tb-ta))
        pose=mixed.hpose(qt,pr,t[0],t[1])
        mt=(mid(t)-ta)/(tb-ta)
        def pc(v):return np.repeat(local.restrict_rational(v[ep],mt,mt)[:1],4,axis=0)
        p0=mixed.hpose(pc(qu),pc(par),ta,tb)
        S=av(self.S);th0=av((self.pole-side*mid(s))/self.S)
        th=rim.box(*sorted((self.pole-side*z)/self.S for z in s))
        ang=rim.box(*u);u0=av(mid(u));half=vec(av((row[1]-row[0])/2) for row in (t,s,u))
        cap=local.cap_frame(pose,S,th,ang,side)
        cap0=local.cap_frame(p0,S,th0,u0,side)
        c0=mixed.cap(p0,S,th0,u0,side,256,False)
        _,ctd=mixed.cap(pose,S,th,ang,side,64,True)
        def jet(cen,gradient):
            mag=vec(mixed.normbox(sum(h*abs(g[k]) for h,g in zip(half,gradient))) for k in range(3))
            return jvec(cen+mag,gradient)
        seq=[(1,0),(0,1),(2,0),(1,1),(0,2)];diff=[];initial=[]
        for i,(j,p) in enumerate(seq):
            old=cap[0][i]
            orig=patch.at(j,p,center=True)-cap0[0][i][0]
            gradient=[patch.at(j,p,nt=1)-old[1],patch.at(j+1,p)-old[2],patch.at(j,p+1)-old[3]]
            initial.append(zvec(orig));diff.append(jet(orig,gradient))
        pos=patch.at(0,0,center=True)-c0
        dpos=jet(pos,[patch.at(0,0,nt=1)-ctd,vec(x.v for x in diff[0]),vec(x.v for x in diff[1])])
        initial.insert(0,zvec(pos));diff.insert(0,dpos)
        cor=[];cor0=[]
        for row,b in zip(self.rows,self.cw):
            if not b:continue
            sc,ww,tc,wt=map(a.frac,[row[0],row[3],row[2],row[5]])
            if s[0]>=sc+ww or s[1]<=sc-ww or t[0]>=tc+wt or t[1]<=tc-wt:continue
            cor.append(correction(row,b,rim.box(*t),rim.box(*s),ang))
            cor0.append(correction(row,b,av(mid(t)),av(mid(s)),u0))
        def calc(cj,ds,theta,corr):
            j,fr,_,P,Ps=cj
            frame,forms,p,ps=moving_frame(j,fr,P,Ps,S)
            return build(j,ds,frame,forms,p,ps,S,av(self.inner),av(self.outer),theta,side,corr)
        return calc(cap,diff,th,cor),calc(cap0,initial,th0,cor0),half

    def check(self,side,ep,ri,t,s,u):
        H,mid,half=self.setup(side,ep,ri,t,s,u)
        if mid is None or H is None:return None
        B=av(F('1.38749'))
        for sign in (-1,1):
            deriv=[(g*B+sign*h).d for g,h in zip(*H)]
            M=[g.v*B+sign*h.v for g,h in zip(*mid)]
            # Midpoint difference along any segment of this complete rectangular domain.
            q=[v+mixed.normbox(sum(abs(d)*l for d,l in zip(g,half))) for v,g in zip(M,deriv)]
            if not (q[0]>0 and q[2]>0 and q[0]*q[2]-q[1]**2>0):return False
        return True


def run(cfg,out):
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing
    global shared
    ctx.prec=120
    shared=Data()
    widths=tuple(map(F,cfg['theta_band']))
    addresses=[]
    for side in (-1,1):
        s=sorted(side*(shared.pole-theta*shared.S) for theta in widths)
        for ri in shared.ix:
            sa,sb=shared.ss[ri:ri+2];l,r=max(sa,s[0]),min(sb,s[1])
            if l>=r:continue
            for ep in range(len(shared.ts)-1):
                for ti,ui in product(range(cfg['nt']),range(cfg['nu'])):
                    addresses.append((side,ep,int(ri),l,r,ti,ui,0,0))
    output=[];good=[];report=dict(source=47495688726,threshold='1.38749',theta=cfg['theta_band'],rounds=[])
    with ProcessPoolExecutor(max_workers=cfg['workers'],mp_context=multiprocessing.get_context('fork')) as pool:
        for level in range(cfg['rounds']):
            if not addresses:break
            leaves=[];jobs=[]
            for addr in addresses:jobs.append((addr,cfg['nt'],cfg['nu']))
            for addr,ok in zip(addresses,pool.map(box_worker,jobs,chunksize=12)):
                if ok:good.append(addr)
                else:leaves.append(addr)
            report['rounds'].append(dict(level=level,tested=len(addresses),proved_here=len(addresses)-len(leaves),
                 remaining=len(leaves),by_side={str(i):sum(q[0]==i for q in leaves) for i in (-1,1)}))
            def record(addr):return [*addr[:3],str(addr[3]),str(addr[4]),*addr[5:]]
            (out/'remaining.json').write_text(json.dumps([record(q) for q in leaves]))
            (out/'proved.json').write_text(json.dumps([record(q) for q in good]))
            (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
            print('FULL_CAP_LATITUDE_DEFICITS',json.dumps(report['rounds'][-1]),flush=True)
            if 4*len(leaves)>cfg['max_next']:break
            addresses=[]
            for side,ep,ri,l,r,ti,ui,dt,du in leaves:
                for jt,ju in product((0,1),repeat=2):addresses.append((side,ep,ri,l,r,2*ti+jt,2*ui+ju,dt+1,du+1))


def box_worker(arg):
    (side,ep,ri,l,r,ti,ui,dt,du),nt,nu=arg
    tn=nt*(2**dt);un=nu*(2**du)
    ta,tb=shared.ts[ep:ep+2]
    t=(ta+(tb-ta)*ti/tn,ta+(tb-ta)*(ti+1)/tn)
    # Use dyadic rational outer endpoints for the true angular cells 2*pi*j/un.
    left=2*arb.pi()*ui/un;right=2*arb.pi()*(ui+1)/un
    u=(F.from_float(np.nextafter(float(left.lower()),-np.inf)),F.from_float(np.nextafter(float(right.upper()),np.inf)))
    if not (av(u[0])<left and av(u[1])>right):raise ArithmeticError('angular endpoint enclosure')
    return bool(shared.check(side,ep,ri,t,(l,r),u))


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
