"""Directed native-disk versus actual curved helix, using an orthonormal frame and the two independent ordered normals."""
import json
import sys
import time
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from flint import ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band

Q=band.Q
def span(x,y):
    return band.box(x.lower(),y.upper())
def slope(x,edge,k,amp):
    if x>edge+Q(.02):
        return amp*(k*edge).tanh()
    if x<edge:
        return amp*(k*x).tanh()
    lo=edge if x>edge else x.lower()
    hi=x.upper() if x<edge+Q(.01) else edge+Q(.01)
    return amp*(k*span(lo,hi)).tanh()
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def angle_diff(a,b,factor,maximum):
    # Uniform positive mean derivative of asin(t) on the segment.
    return (a-b)*factor*span(Q(1),1/(1-(factor*maximum)**2).sqrt())

@lru_cache(maxsize=3000)
def hel(lo,hi,l,r):
    g=band.data(lo,hi);v=band.interval(l,r);U=g['U'];om=g['om']
    th=g['angle']*(1-(band.arb.pi()*v).cos())/2
    t=th.sin();c=th.cos()
    # L-ci is computed as an integral of a nonnegative function, so it stays tight near the joining point.
    L=om/band.rate*th+band.extra*v
    diff=om/band.rate*(th-t);sj=om/band.rate*(1-c)
    for j in range(6):
        z=v*band.interval(F(j,6),F(j+1,6))
        q=g['angle']*(1-(band.arb.pi()*z).cos())/2
        diff+=band.extra*v/6*(1-q.cos());sj+=band.extra*v/6*q.sin()
    return g,[-U*diff/om**2,g['first']+L-diff/om**2,-sj/om],[U*t/om,t/om,c]

@lru_cache(maxsize=50000)
def native_x(lo,hi,l,r):
    g=band.data(lo,hi);x=band.interval(l,r)
    lam=g['lam'];p=g['P'];stop=Q(3.27)-p*g['fy'];length=stop-x
    k=Q(.99);edge=Q(3.2);maximum=g['Pmax'];a=slope(x,edge,k,Q(1))
    diff=angle_diff(p,a,lam,maximum);s0=(lam*a);c0=(1-s0**2).sqrt()
    sc=band.Q(0);ss=band.Q(0);sn=band.Q(0)
    for j in range(6):
        param=x+length*band.interval(F(j,6),F(j+1,6))
        b=slope(param,edge,k,Q(1))
        da=angle_diff(b,p,lam,maximum)
        sc+=da.cos()/6;ss+=da.sin()/6
        sn+=angle_diff(b,a,lam,maximum).sin()/6
    return length*sc,length*ss,length*sn,diff,s0,c0,a

@lru_cache(maxsize=20000)
def native_y(lo,hi,l,r):
    g=band.data(lo,hi);y=band.interval(l,r);dy=g['y']-y
    lam=g['lam'];qstar=g['qs'];qmax=g['qm'];scale=Q(.004)/Q(.3)
    q=slope(y,Q(.85),Q(.3),scale)
    mid=span(y,g['y']) if y<g['y'] else (span(g['y'],y) if y>g['y'] else band.box(min(y.lower(),g['y'].lower()),max(y.upper(),g['y'].upper())))
    qq=slope(mid,Q(.85),Q(.3),scale)
    sb=qq/lam;cb=(1-sb**2).sqrt();b=q/lam;b0=(1-b**2).sqrt()
    d0=angle_diff(qq,qstar,1/lam,qmax);db=angle_diff(qq,q,1/lam,qmax)
    sy=[g['si']*sb,g['c']*cb+g['a']*g['co']*sb,g['co']*d0.sin()/g['pp']]
    return [dy*i for i in sy],dy*db.sin(),b,b0,angle_diff(qstar,q,1/lam,qmax),q

def decide(cell):
    lo,hi,l,r,s,t,x,X,y,Y=cell
    g,base,N=hel(lo,hi,l,r);S=band.interval(s,t)
    Z=[base[0]+S,base[1]-S*g['U'],base[2]]
    world_x=g['start'][0]+g['co']*Z[0]-g['si']*(g['a']*Z[1]+g['c']*Z[2])
    n_x=g['co']*N[0]-g['si']*(g['a']*N[1]+g['c']*N[2])
    if not world_x-abs(n_x)>0:
        return 0
    world_y=g['by']+g['c']*Z[1]-g['a']*Z[2]
    n_y=g['c']*N[1]-g['a']*N[2]
    if world_y-abs(n_y)>Q(Y)+1 and world_y>Q(1)+Q(1.205)*Q(Y):
        return 1
    A,B,C,da,sa,ca,p=native_x(lo,hi,x,X)
    dy,db,sb,cb,diff,q=native_y(lo,hi,y,Y)
    dx=[A,g['a']*B,g['c']*B]
    delta=[dx[j]+dy[j]+Z[j] for j in range(3)]
    d2=sum(band.sq(c) for c in delta)
    if d2>4:return 2
    den=(1-(p*q)**2).sqrt()
    normal=[cb*da.sin()/den,(g['co']*da.cos()*diff.sin()-g['si']*da.sin()*g['c']*g['pp']*sb)/(den*g['pp']),(g['c']*cb*da.cos()+g['a']*ca*sb)/den]
    incoming=(cb*C+ca*db)/den+dot(normal,Z)
    if d2>2*abs(incoming) and d2>2*abs(dot(N,delta)):return 3
    return 0

def screen():
    import numpy as np
    from scipy.optimize import minimize
    from scipy.spatial import cKDTree
    from numpy.polynomial.legendre import leggauss
    nodes,weights=leggauss(12)
    def points(lam,v,s):
        h=band.he.Helix(float(lam),.15,5.89)
        v=np.asarray(v);s=np.asarray(s);th=h.angle*(1-np.cos(np.pi*v))/2
        tv=v[:,None]*(nodes+1)/2
        thin=h.angle*(1-np.cos(np.pi*tv))/2
        ci=h.om/.985*np.sin(th)+.03*v/2*(np.cos(thin)@weights)
        si=h.om/.985*(1-np.cos(th))+.03*v/2*(np.sin(thin)@weights)
        L=h.om/.985*th+.03*v
        t=h.T0;a=h.U;om=h.om;D=h.D0;J=h.H0;B=-J
        H=h.start+(h.first+(L*a*a+ci)/om**2)[:,None]*t+(a*(L-ci)/om**2)[:,None]*J+si[:,None]*D/om+s[:,None]*(B-a*t)
        N=(np.sin(th)/om)[:,None]*(t-a*J)-np.cos(th)[:,None]*D
        return H,N
    grid=np.array(np.meshgrid(np.linspace(0,3.22,111),np.linspace(0,1,41),indexing='ij')).reshape(2,-1)
    grid[1]*=(1-(grid[0]/3.3)**128)**(1/128)
    soft=np.array(np.meshgrid(np.linspace(0,1,97),np.linspace(0,.15,7),indexing='ij')).reshape(2,-1)
    found=[]
    for lam in np.linspace(.02,1,33):
        P,n=band.he.soft.disk.cartesian(*grid,lam);P=P[:,0]
        H,N=points(lam,*soft)
        for direction in (0,1):
            for sign in (-1,1):
                if direction==0:
                    dist,idx=cKDTree(P).query(H+sign*N)
                    i=np.argmin(dist);j=idx[i]
                else:
                    dist,idx=cKDTree(H).query(P+sign*n)
                    j=np.argmin(dist);i=idx[j]
                found.append([float(dist.min()),direction,sign,float(lam),*soft[:,i],*grid[:,j]])
    found.sort()
    refined=[]
    for direction in (0,1):
        for sign in (-1,1):
            row=next(z for z in found if z[1]==direction and z[2]==sign)
            def objective(vector):
                l,v,s,x,frac=vector
                y=frac*(1-(x/3.3)**128)**(1/128)
                H,N=points(l,[v],[s]);P,n=band.he.soft.disk.cartesian(np.array([x]),np.array([y]),l)
                d=H[0]+sign*N[0]-P[0,0] if direction==0 else P[0,0]+sign*n[0]-H[0]
                return float(d@d)
            initial=np.array(row[3:]);initial[-1]/=(1-(initial[-2]/3.3)**128)**(1/128)
            ans=minimize(objective,initial,bounds=[(.02,1),(0,1),(0,.15),(0,3.22),(0,1)],method='L-BFGS-B',options={'ftol':1e-14,'maxiter':100})
            result=ans.x.copy();result[-1]*=(1-(result[-2]/3.3)**128)**(1/128)
            refined.append([float(np.sqrt(ans.fun)),direction,sign,*list(result)])
    return dict(finite_screen=found,refined=refined)

def main(cfg,out):
    ctx.prec=112;out.mkdir(exist_ok=True)
    if not cfg.get("restore_partitions"):
        diagnostics=screen();(out/"first-cross-screen.json").write_text(json.dumps(diagnostics)+"\n");print("TRUE_CROSS_SCREEN",json.dumps(diagnostics["refined"]),flush=True)
    jobs=[(F(1,50),F(1),F(0),F(1),F(0),F(3,20),F(0),F(161,50),F(0),F(1),0)]
    if cfg.get('restore_partitions'):
        jobs=[]
        for fname in cfg['restore_partitions']:
            d=json.loads((Path(sys.argv[2])/fname).read_text())
            jobs.extend(tuple([F(i) for i in z[:-1]]+[int(z[-1])]) for z in d['remaining']+d['queued'])
    proved=[0]*4;kept=[];left=[];calls=0;tic=time.perf_counter()
    while jobs and calls<cfg['budget']:
        *cell,dep=jobs.pop();calls+=1
        result=decide(cell)
        if result:
            proved[result]+=1;kept.append([result,*map(str,cell)]);continue
        if dep>=cfg['max_depth']:
            left.append([*map(str,cell),dep]);continue
        spans=[float(cell[2*j+1]-cell[2*j])*weight for j,weight in enumerate([5.0,3.0,.6,.75,.65])]
        j=spans.index(max(spans));m=(cell[2*j]+cell[2*j+1])/2
        c=cell.copy();c[2*j+1]=m;jobs.append((*c,dep+1))
        c=cell.copy();c[2*j]=m;jobs.append((*c,dep+1))
    r=dict(calls=calls,proved=proved,remaining=len(left),queued=len(jobs),seconds=time.perf_counter()-tic)
    (out/'whole-native-helical-cross-partition.json').write_text(json.dumps(dict(accepted=kept,remaining=left,queued=[[*map(str,z[:-1]),z[-1]] for z in jobs]))+'\n')
    (out/'summary.json').write_text(json.dumps(r)+'\n');print('WHOLE_NATIVE_CROSS',json.dumps(r),flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
