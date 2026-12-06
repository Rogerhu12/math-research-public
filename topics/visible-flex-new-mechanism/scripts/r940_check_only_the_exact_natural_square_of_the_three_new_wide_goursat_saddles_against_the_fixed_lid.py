"""Use the unchanged open natural square of the three actual wide Goursat upper disks at t=pi/4."""
import itertools,json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
import strict

# The outer source label indexed by j has middle static phase w=e^{it} q e^{i pi j/12}.
# The square coordinates e^{i pi/4}w at t=pi/4 are i q e^{i pi j/12}.
KEEP=np.array([*range(49),*(49+j for j in (3,9,15,21))])
U=strict.U
BOUND=2090000
def select(data):
    return {k:data[k][KEEP] if k in ('upper','normal','distance') else data[k] for k in data}
def fixtures(data):
    items=[strict.Fixture(select(data),*strides) for strides in ((3,5),(2,3),(1,1))]
    for m in items:m.pole_radius=BOUND
    return items
def admitted_shells(m,A,den):
    # Seek a deliberately strict witness for this finite priced system only.
    rot=[(p@A.T)//den for p in m.xx]
    n=(m.n@A.T)//den
    center=m.yy[1][None,:,:]-rot[1][:,None,:]
    required=strict.pack(center,m.dist-40)
    required=np.vstack((np.array([[0,0,0,BOUND-40]],dtype=np.int64),required))
    bins=len(m.loss)-1
    def loss(x):
        # An upper estimate for r(asin(x)-x) using the next bin; the published table is a lower
        # estimate with less than four units slack in its enclosures for these point inputs.
        j=np.minimum(bins,(np.minimum(U,abs(x)+8)*bins+U-1)//U)
        return m.loss[j]+5
    v=m.dist-loss(n[:,None,2])-loss(m.m[None,:,2])-40
    lo=int(np.max(center[:,:,2]-v));hi=int(np.min(center[:,:,2]+v))
    forbidden=[]
    for s,j,k in ((0,0,2),(-1,1,2),(1,-1,2),(-1,0,1),(1,0,1),(0,-1,1),(0,1,1)):
        Z=m.yy[j+1][None,:,:]-rot[s+1][:,None,:]
        forbidden.append(strict.pack(Z,k*strict.R+40))
    return required,np.vstack(forbidden),lo,hi
def intervals(upper,lower,lo,hi,x,y):
    if lo>=hi:return None
    # Float here only proposes a candidate. All constraints are rechecked as integer squares.
    def vertical(S):
        return S[:,3]**2-(S[:,0]-x)**2-(S[:,1]-y)**2
    d=vertical(upper)
    if np.min(d)<0:return None
    k=np.sqrt(d.astype(float))
    lo=max(lo,int(np.ceil(np.max(upper[:,2]-k))))
    hi=min(hi,int(np.floor(np.min(upper[:,2]+k))))
    if lo>=hi:return None
    d=vertical(lower)
    use=(d>0)&(lower[:,2]+lower[:,3]>=lo)&(lower[:,2]-lower[:,3]<=hi)
    z=lower[use,2];h=np.sqrt(d[use].astype(float))
    a=z-h;b=z+h
    cur=float(lo);choices=[]
    for j in np.argsort(a):
        if a[j]>cur:choices.append((cur,min(hi,a[j])))
        cur=max(cur,b[j])
        if cur>=hi:break
    if cur<hi:choices.append((cur,hi))
    for l,r in sorted(choices,key=lambda pair:pair[1]-pair[0],reverse=True):
        if r-l<1:continue
        v=np.array([x,y,int(round((l+r)/2))],dtype=np.int64)
        if (np.all(np.sum((upper[:,:3]-v)**2,axis=1)<=upper[:,3]**2)
            and np.all(np.sum((lower[:,:3]-v)**2,axis=1)>=lower[:,3]**2)
            and lo<=v[2]<=hi):return v.tolist()
    return None
def seek(m,A,den):
    upper,lower,lo,hi=admitted_shells(m,A,den)
    if lo>hi:return None
    for depth in (7,9,11,13):
        stats=np.zeros(4,dtype=np.int64)
        if strict.fn(upper,len(upper),lower,len(lower),lo,hi,depth,stats):return None
        half=2359296//(1<<depth)
        for dx,dy in ((0,0),(-1,-1),(1,1),(1,-1),(-1,1)):
            pos=intervals(upper,lower,lo,hi,int(stats[2]+dx*half),int(stats[3]+dy*half))
            if pos is not None:return pos
    return None
def volume(nodes):
    return sum((Fraction(1,8**d) for d,*_ in nodes),Fraction())
def main(source,old,face,out,maxdepth):
    out.mkdir(exist_ok=True,parents=True)
    with np.load(source) as f:items=fixtures(f)
    prev=json.loads(old.read_text());assert prev['face']==face and prev['remaining']==[]
    todo=prev['discharged']
    assert len(set(map(tuple,todo)))==len(todo) and volume(todo)==1
    done=[];admitted=[];proof_cost=0;at=time.time();saver=0
    for level in range(min(n[0] for n in todo),maxdepth+1):
        here=[r for r in todo if r[0]==level]
        todo=[r for r in todo if r[0]!=level]
        # A point admitted by the new reduced necessary system is informative and is enough to stop
        # this screening stage. An unresolved angular cell is always written as such instead.
        new=[];count=0
        for ii,(d,i,j,k) in enumerate(here):
            A,den,dq=strict.quat(face,(i,j,k),d)
            ok=False
            for model,h in zip(items,(5,7,9)):
                ok,c=model.test(A,den,dq,h);proof_cost+=c
                if ok:break
            if ok:done.append([d,i,j,k]);continue
            if count<18:
                # A thin first screen before forming the full strict point system.
                miss,c=items[0].test(A,den,0,7);proof_cost+=c
                if not miss:
                    count+=1
                    pos=seek(items[-1],A,den)
                    if pos is not None:
                        admitted.append(dict(d=d,i=i,j=j,k=k,translation=pos,rotation_numerator=A.tolist(),denominator=den))
                        todo += here[ii:]
                        break
            if level<maxdepth:
                new.extend([d+1,2*i+p,2*j+q,2*k+r] for p,q,r in itertools.product((0,1),repeat=3))
            else:new.append([d,i,j,k])
        todo+=new
        assert volume(todo)+volume(done)==1
        data=dict(chart=face,upper_labels=KEEP.tolist(),pole_radius=BOUND,translation_boxes=proof_cost,
                  retained=todo,discharged=done,admitted_finite_relaxation=admitted,elapsed=time.time()-at)
        (out/'certificate.json').write_text(json.dumps(data,separators=(',',':')))
        print('FROZEN_NATURAL_SQUARE_POSE',face,level,'closed_volume',str(volume(done)),'open_cells',len(todo),
              'translation_boxes',proof_cost,'admitted',admitted,'elapsed',round(time.time()-at,3),flush=True)
        if admitted or not todo:break
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),Path(sys.argv[4]),int(sys.argv[5]))
