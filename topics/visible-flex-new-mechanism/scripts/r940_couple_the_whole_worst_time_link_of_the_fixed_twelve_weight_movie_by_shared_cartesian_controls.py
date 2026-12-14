"""Couple all controls of one complete physical link by a single
primal-dual projection. Inspect the two adjacent real links as well.
The reference tensor and the previous 72 corrections do not change.
Only sampled values are reported.
"""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
from r940_minimize_the_true_spectral_peak_of_a_constant_convex_combination_of_quarter_time_metrics import weighted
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

def read(path,digest):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    v=np.zeros(285,dtype=np.int64)
    for i,w in json.loads(raw).items():v[int(i)]=int(w)
    assert v.min()>=0 and v.sum()==10**10
    return v*1.e-10


uncut=physical.corrected

def addsteps(D,grid,plan,base,repairs,parent,steps,times):
    V=basis(D,parent[0],False)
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
        yield k*steps+int(round(t*steps)),F+P,Z+P


def blend(t):
    # Five coefficients of an extra piecewise linear displacement over
    # a complete link. Fade the two endpoint values into adjacent links.
    c=np.zeros(5)
    if t<0:c[0]=max(0.,1.+t)
    elif t>1:c[-1]=max(0.,2.-t)
    else:
        k=min(int(4*t),3)
        a=4.*t-k
        c[k]=1.-a;c[k+1]=a
    return c

def blocksolve(patches,D,R,mu,x0,cap,cycles):
    # On each row B times a convex combination of controls, Jensen
    # bounds the normal matrix by its weighted block diagonal. Use
    # that as a primal metric, retaining all off-diagonal residuals.
    records=[]
    matrices=[.035*t for t in R]
    tau=.98;sig=.98
    for sample,items in enumerate(patches):
        if not items[0] and not items[1]:continue
        rows=items[0]+items[1]
        metric=sum(len(a) for a,b in items[0])
        B=sp.vstack([b for a,b in rows],format='csr')
        d=np.concatenate([a for a,b in rows])
        BT=B.T.tocsr()
        Q=BT@B
        w=[(j,v) for j,v in enumerate(D[sample]) if v>0.]
        assert abs(sum(v for j,v in w)-1.)<1.e-12
        for j,v in w:matrices[j]+=v*Q
        records.append((w,B,d,BT,metric,np.zeros(len(d))))
    solve=[factor(a+tau*mu*t) for a,t in zip(matrices,R)]
    mix=lambda w,x:sum(v*x[j] for j,v in w)
    x=x0.copy();z=x.copy()
    for step in range(cycles):
        accum=np.zeros_like(x);active=[]
        for w,B,d,BT,k,u in records:
            u+=sig*(d+B@mix(w,z))
            if k:active.append(u[:k])
        top=threshold(np.concatenate(active),cap)
        for w,B,d,BT,k,u in records:
            u[:k]=np.maximum(0.,u[:k]-top)
            u[k:]=np.maximum(0.,u[k:])
            p=BT@u
            for j,v in w:accum[j]+=v*p
        for j in range(len(x)):
            q=solve[j](matrices[j]@x[j]-tau*accum[j])
            z[j]=2.*q-x[j];x[j]=q
    rel=hard=0.
    for w,B,d,BT,k,u in records:
        vals=d+B@mix(w,x)
        if k:rel=max(rel,float(np.max(vals[:k])))
        if k<len(vals):hard=max(hard,float(np.max(vals[k:])))
    return x,rel*1.e6,hard*1.e6,sum(len(r[2]) for r in records)

def scoretrial(V,images,trial,D):
    result=[]
    for r,(i,F,Z) in enumerate(images):
        T=V.apply(D[r]@trial)
        result.append(assess(V,F+T,Z+T,i))
    a=np.array(result)
    return (a[:,0].max(),a[:,1].max(),a[:,2].max(),a[:,3].max(),int(np.argmax(a[:,1])))

def iterates(V,G,images,sparse,D,goal,n,cycles):
    R=[]
    base=.0003*G.reg+.20*sum(A.T@A for A in G.maps[0])
    for i,U,Z in sparse:
        H=G.normal(1,U)[0]
        R.append(H+base)
    patches=[([],[]) for _ in images]
    x=np.zeros((len(R),G.n))
    y=x.copy()
    state=scoretrial(V,images,x,D)
    report("BEFORE",state=state,memory=memory())
    for phase in range(14):
        cut=max(goal-.5e-6,(state[1]-max(1.5,.15*state[1]))*1.e-6)
        for l,(i,F,Z) in enumerate(images):
            u=D[l]@y;P=V.apply(u)
            X=F+P;Y=Z+P
            item=contact(V,X,cut,1450,n)
            rows,guards=patches[l]
            if item is not None:
                level,B,_=item
                rows.append((level-goal-B@u,B))
            hits=[0.,0.,0.,0.,0.]
            for z,B in focal(V,X,V.N.cfg['R'],n,.9955,280,.018,hits):
                guards.append((z+.018*.0031-B@u,B))
            for z,B in limits(V,Y[0],X[0],n,i,hits):
                guards.append((4.*(z-B@u),4.*B))
        mu=max(.06,1.05*.68**phase)
        cap=min(.12,.006*1.6**phase)
        y,rel,hard,m=blocksolve(patches,D,R,mu,x,cap,cycles)
        best=state
        alpha=0.
        for a in (1.,.625,.375,.25,.125,.0625,.03125,.015625):
            values=scoretrial(V,images,x+a*(y-x),D)
            if values[0]<best[0]:
                best=values;alpha=a
            elif alpha:break
        x+=alpha*(y-x)
        state=best
        report("CUT",phase=phase,state=state,alpha=alpha,affine=goal*1.e6+rel,
               excess=hard,rows=m,sec=time.monotonic()-start,memory=memory())
        if state[0]<goal*1.e6:break
    return x,state

def verify(setup,grid,move,plan,base,repairs,parent,table,w,az,n,steps,first):
    times=list(range((first-1)*steps,(first+2)*steps+1))
    records=np.zeros((len(times),5))
    for l in range(0,102,17):
        D=Domain(setup,setup.sites[l:l+18],az,n)
        V=basis(D,move,False)
        V.mult=weighted(D,grid,plan,base,repairs,w)
        for r,(i,F,Z) in enumerate(addsteps(D,grid,plan,base,repairs,parent,steps,times)):
            assert times[r]==i
            before=assess(V,F,Z,i)
            T=V.apply(blend(i/steps-first)@table)
            after=assess(V,F+T,Z+T,i)
            records[r]=np.maximum(records[r],[before[1],after[1],before[2],after[2],after[3]])
        assert r+1==len(times)
    active=records[steps:2*steps+1]
    report("AUDIT",az=az,rad=n,sub=steps,peak=active.max(axis=0).tolist(),
           at=(first+float(active[:,1].argmax())/steps),
           quarters=active[::steps//4].max(axis=0).tolist(),
           neighbors=records.max(axis=0).tolist(),elapsed=time.monotonic()-start)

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
   
   
    w=read('weights.json','f1140a75d209550c05bf287c22cda1619fa01361575a75015777fb5382c717d4')

    with np.load("preceding.npz",allow_pickle=False) as p:
        parent=(dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p["y"])
        assert int(p["steps"])==1 and parent[1].shape==(72,7222)

    first=43
    move=parent[0]
    times=list(range(first*steps,(first+1)*steps+1))
    D=Domain(setup,setup.sites,az,n)
    V=basis(D,move,False)
    V.mult=weighted(D,grid,plan,base,repairs,w)
    A=Domain(setup,setup.sites,120,1)
    G=basis(A,move,True)
    marks=list(range(first*4,(first+1)*4+1))
    images=list(addsteps(D,grid,plan,base,repairs,parent,steps,times))
    sparse=list(addsteps(A,grid,plan,base,repairs,parent,4,marks))
    assert [i for i,F,Z in images]==times and [i for i,U,Z in sparse]==marks
    Dtime=np.array([blend(i/steps-first) for i in times])
    table,state=iterates(V,G,images,sparse,Dtime,goal,n,int(sys.argv[10]))
    path=Path("coupled-link.npz")
    np.savez(path,y=table,first=first,subdivisions=steps,angular=move['angular'],knots=move['knots'])
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(table.astype('<f8').tobytes()).hexdigest(),
           shape=list(table.shape),scores=state,seconds=time.monotonic()-start)
    del images,sparse,D,A,V,G
    for a,b,k in [(az,n,steps),(720,5,16),(960,6,24)]:
        verify(setup,grid,move,plan,base,repairs,parent,table,w,a,b,k,first)

if __name__=="__main__":walk()
