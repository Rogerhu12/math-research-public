"""Retain both earlier corrections under the original stored tensor
and add Cartesian coefficients on the active portions of a finer grid.
Every purchased position is evaluated on the enlarged true domain.
Numerical comparisons only.
"""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
import r940_a_symmetric_tensor_spline_on_the_actual_middle_with_intrinsic_curvature_and_full_clock_audits as carrier
from itertools import chain

def threshold(data,total):
   active=data[data>0.]
   if not len(active) or active.sum()<=total:return 0.
   for _ in range(120):
       q=(active.sum()-total)/len(active)
       v=active[active>q]
       if len(v)==len(active):return q
       active=v
   x=np.sort(active)[::-1]
   return np.max((np.cumsum(x)-total)/np.arange(1,len(x)+1))

def propose(R,rows,limits,C,mu,x0,cycles,price):
   band=rows+limits
   B=sp.vstack([q[1] for q in band],format='csr')
   n=sum(len(q[0]) for q in rows)
   f=np.concatenate([q[0] for q in band])
   y=f+B@x0
   if C is not None:B=(B@C).tocsr()
   used=np.flatnonzero((np.asarray(B.power(2).sum(axis=0)).ravel()>1.e-20)|(abs(x0)>0.))
   B=B[:,used]
   solve=factor(B.T@B+mu*R[used][:,used])
   BT=B.T.tocsr()
   for it in range(cycles):
       x=solve(BT@(y-f))
       r=f+B@x
       m=2.*r-y
       top=threshold(m[:n],price)
       m[n:]=np.minimum(m[n:],0.);m[:n]=np.minimum(m[:n],top)
       y+=1.57*(m-r)
   step=np.zeros_like(x0);step[used]=x
   return step, float(max(0.,r[:n].max())), n, len(f)-n,len(used)

def assess(V,F,Z,k):
    E=normop(err(*whiten(F,V.mult)))
    y=E.max()
    radius=gap=0.
    if k==0:
        radius=float(np.sqrt(dot(F[0],F[0])).max())
        gap=float(F[0,0,0,0]-F[0,1,0,-1])
    shift=float(np.sqrt(dot(Z[0],Z[0])).max())
    fc=float(V.N.residual(V.X,F,False,False,True)['focus'][0])
    cost=y+.030*max(0.,fc-.9991)+2.*max(0.,shift-.0008)
    if k==0:cost+=3.*max(0.,radius-1.49325,.89638-gap)
    idx=np.unravel_index(E.argmax(),E.shape)
    return (cost*1.e6,float(y*1.e6),fc,shift,radius,gap,float(V.N.v[idx[0]]),float(V.N.phi[idx[1]]))

def minimize(V,F,Z,k,x,y,price):
    # The full matrix at each trial fraction is a quadratic in that fraction.
    # Fast price first, followed by the full spatial curvature calculation.
    U=V.apply(x);X=F+U
    D=V.apply(y-x)
    a,b=whiten(X,V.mult)
    r,s=whiten(D,V.mult)
    E0=err(a,b)
    E2=np.array([dot(r,r),np.sqrt(2.)*dot(r,s),dot(s,s)])
    E1=err(a+r,b+s)-E0-E2
    levels=[]
    for t in (1.,.75,.5,.375,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
        e=float(normop(E0+t*(E1+t*E2)).max())*1.e6
        levels.append((e,t))
    steps=[]
    for val,t in sorted(levels):
        if val>price[0]+.0000005:continue
        if len(steps)>=5:break
        q=assess(V,X+t*D,Z+U+t*D,k)
        steps.append((float(t),q[0],q[1],q[2]))
        if q[0]<price[0]:price=q;best=t
    return locals().get('best',0.),price,steps

def solve_one(k,F,Z,U,V,G,C,goal,n):
    H,_,_,_,_,_=G.normal(0 if k==0 else 1,U)
    R=H+.0003*G.reg+.20*sum(A.T@A for A in G.maps[0])
    if k==284:R=C.T@(R@C)
    else:C=None
    rows=[];guards=[];x=np.zeros(G.n)
    incoming=best=assess(V,F,Z,k)
    y=x.copy()
    polls=[];stale=0
    for phase in range(13):
        if best[0]<goal*1.e6:break
        # Each fresh tentative minimizer gets its own contact cuts, even
        # if its full step was rejected by a previously unseen direction.
        P=V.apply(y)
        X=F+P;Y=Z+P
        cut=max(goal-.50e-6,(best[1]-max(1.5,.13*best[1]))*1.e-6)
        item=contact(V,X,cut,4800,n)
        if item is not None:
            level,B,_=item
            rows.append((level-goal-B@y,B))
        hits=[0.,0.,0.,0.,0.]
        for z,B in focal(V,X,V.N.cfg['R'],n,.9966,560,.026,hits):
            guards.append((z+.026*.00295-B@y,B))
        for z,B in limits(V,Y[0],X[0],n,k,hits):
            guards.append((4.*(z-B@y),4.*B))
        if not rows:break
        mu=max(.045,.65*.67**phase)
        mass=min(.08,.003*1.55**phase)
        y,excess,m,b,used=propose(R,rows,guards,C,mu,x,95,mass)
        val=best[0]
        t,best,steps=minimize(V,F,Z,k,x,y,best)
        if t:x=x+t*(y-x)
        stale=stale+1 if val-best[0]<.001 else 0
        polls.append((phase,round(best[1],6),t,round(goal*1.e6+excess*1.e6,5),m,b,used))
        if stale>=4 and phase>=6:break
    report("POSITION",clock=k,source=incoming,saved=best,rounds=polls,
           seconds=time.monotonic()-start,memory=memory())
    return x,best

def read(setup):
    path=Path('material-spline.npz')
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='f508bb0f6667f012e10efa302329d2f9dcd2a2a3ca60f38aafb19f8bac51e3a3'
    with np.load(path,allow_pickle=False) as p:
        coeff,cap=p['coeff'],p['cap']
        az,n=int(p['az']),int(p['n'])
    assert hashlib.sha256(coeff.astype('<i8').tobytes()).hexdigest()=='64c4c9ba6dd58fc55c66f54c5e64c39e65ba34d2f0844ae086340ae20cfa9a66'
    N=Domain(setup,setup.sites,az,n).N
    assert len(N.v)==coeff.shape[0] and len(N.phi)==coeff.shape[1]
    return N.v.copy(),N.phi.copy(),coeff,cap

def weighted(D,grid,plan,base,repairs,w):
    _,Y=carrier.middle(D,grid,base)
    C,K=carrier.geometry(Y,carrier.derivatives(w,D,.75))
    return C


uncut=physical.corrected

def addsteps(D,grid,plan,base,repairs,parent,steps,times):
    V=basis(D,parent[0],False)
    old=basis(D,parent[2],False)
    def selected(D,G,plan,x,steps):
        for i,t,Y in physical.physical(D,plan,steps):
            if steps*i+int(round(steps*t)) not in times:continue
            z=sum(r*u for r,u in zip(physical.blend(t),x[4*i:4*i+5]))
            Z=G.apply(z)
            yield i,t,Y+Z,Z
    stream=whole(D,grid,plan,base,repairs,steps)
    while True:
        try:
            physical.corrected=selected
            k,t,F,Z=next(stream)
        except StopIteration:
            break
        finally:
            physical.corrected=uncut
        P=V.apply((1.-t)*parent[1][k]+t*parent[1][k+1])
        clock=k*steps+int(round(t*steps))
        P+=old.apply(parent[3][times.index(clock)])
        yield clock,F+P,Z+P

def verify(setup,grid,move,plan,base,repairs,parent,steps,times,table,w,az,n):
    rows=np.zeros((len(times),6));old=np.zeros_like(rows)
    for j in range(0,102,17):
        D=Domain(setup,setup.sites[j:j+18],az,n)
        V=basis(D,move,False)
        V.mult=weighted(D,grid,plan,base,repairs,w)
        for r,(i,F,Z) in enumerate(addsteps(D,grid,plan,base,repairs,parent,steps,times)):
            assert i==times[r]
            T=V.apply(table[r])
            for v,x,y in [(rows,F+T,Z+T),(old,F,Z)]:
                q=assess(V,x,y,i or j)
                v[r]=np.maximum(v[r],q[:6])
        assert r+1==len(times)
        report("PROBE",span=j,az=az,rad=n,elapsed=time.monotonic()-start,memory=memory())
    for i,a,b in zip(times,old,rows):
        report("AUDIT",az=az,rad=n,clock=i,subdivisions=steps,
               old=a[1:].tolist(),peak=b[1:].tolist(),elapsed=time.monotonic()-start)

def walk():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af)
    plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    az,n,steps=map(int,sys.argv[6:9]);goal=float(sys.argv[9])*1.e-6
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
    base=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
   
    repairs=restore()
    report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
           total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
    assert len(setup.sites)==103 and az%240==0
   
   
    w=read(setup)

    with np.load("preceding.npz",allow_pickle=False) as p:
        parent=(dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p["y"])
        assert int(p["steps"])==1 and parent[1].shape==(72,7222)
    with np.load("finer.npz",allow_pickle=False) as p:
        times1=p['times'].tolist()
        assert int(p['subdivisions'])==steps and p['y'].shape==(5,24263)
        parent=(*parent,dict(knots=p['knots'].tolist(),angular=int(p['angular'])),p['y'])
    v=np.asarray(setup.sites)
    more=(v[1:]+v[:-1])*.5
    move=dict(angular=int(sys.argv[10]),knots=sorted(set(v)|set(more[(more>.042)&(more<.42)])))
    times=[0,steps//6,steps,39*steps,44*steps+steps//2]
    assert times1==times
    D=Domain(setup,setup.sites,az,n)
    V=basis(D,move,False)
    V.mult=weighted(D,grid,plan,base,repairs,w)
    A=Domain(setup,setup.sites,240,2)
    G=basis(A,move,True)
    C=None
    report("TRIAL",shape=[int(G.n),len(times)],R=float(V.N.cfg['R']),elapsed=time.monotonic()-start)
    table=np.empty((len(times),G.n));scores=[]
    for r,((i,F,Z),(l,U,_)) in enumerate(zip(
         addsteps(D,grid,plan,base,repairs,parent,steps,times),
         addsteps(A,grid,plan,base,repairs,parent,steps,times))):
        assert i==l==times[r]
        clock=284 if i==71*steps else (0 if i==0 else 4.*i/steps)
        table[r],state=solve_one(clock,F,Z,U,V,G,C,goal,n)
        scores.append(state)
    assert r+1==len(times)
    path=Path("refined-times.npz")
    np.savez(path,y=table,times=times,subdivisions=steps,angular=move['angular'],knots=move['knots'])
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(table.astype('<f8').tobytes()).hexdigest(),
           shape=list(table.shape),peak=np.max(scores,axis=0)[:4].tolist(),
           radius=scores[0][4],gap=scores[0][5],seconds=time.monotonic()-start)
    del F,U,Z,V,A,G,D
    for a,b in [(1200,10),(1440,12)]:
        verify(setup,grid,move,plan,base,repairs,parent,steps,times,table,w,a,b)

if __name__=="__main__":walk()
