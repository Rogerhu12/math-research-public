"""Directed whole-patch focal tests on the exact spatial and temporal net."""
import json, pathlib, os, time
import numpy as np
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as obj

SX=2**16
WX=2**24
R=4741/5000
BATCH=160
DIRS=[(1,0),(0,1),(2,0),(1,1),(0,2)]
down=lambda x:np.nextafter(x,-np.inf)
up=lambda x:np.nextafter(x,np.inf)


def elev(A,axis):
    A=np.moveaxis(A,axis,0);deg=len(A)
    a=np.arange(1,deg,dtype=float)/deg
    a=a.reshape((len(a),)+(1,)*(A.ndim-1))
    return np.moveaxis(np.concatenate([A[:1],a*A[:-1]+(1-a)*A[1:],A[-1:]]),0,axis)


def derivative_net(P):
    ans=[]
    for i,j in DIRS:
        val=np.diff(np.diff(P,n=i,axis=2),n=j,axis=3)
        multiplier={(1,0):5,(0,1):5,(2,0):20,(1,1):25,(0,2):20}[i,j]
        val=multiplier*val
        assert np.max(abs(val))<2**53
        val=val.astype(float)/obj.D
        assert np.max(abs(val))<15
        for _ in range(i):val=elev(val,2)
        for _ in range(j):val=elev(val,3)
        ans.append(val)
    return np.stack(ans,axis=-2)


def subdiv(A,axis):
    rows=np.moveaxis(A,axis,0);left=[rows[0]];right=[rows[-1]]
    while len(rows)>1:
        rows=.5*(rows[:-1]+rows[1:])
        left.append(rows[0]);right.append(rows[-1])
    return np.moveaxis(np.array(left),0,axis),np.moveaxis(np.array(right[::-1]),0,axis)


def plus(a,b):return down(a[0]+b[0]),up(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def minus(a,b):return plus(a,neg(b))
def mul(a,b):
    products=np.stack([a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]])
    return down(products.min(0)),up(products.max(0))
def square(a):
    return np.maximum(0.,down(np.maximum(np.maximum(a[0],-a[1]),0.)**2)),up(np.maximum(abs(a[0]),abs(a[1]))**2)
def part(A,i,j):return A[0][:,i,j],A[1][:,i,j]
def scale_pos(A,x):return down(A[0]*x),up(A[1]*x)


def classify(net):
    count=len(net);m=net.reshape(count,72,5,3).mean(1)
    t=m[:,:2]
    f=np.linalg.inv(np.linalg.cholesky(t@t.swapaxes(1,2)))
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=np.einsum('bjd,bd->bj',m[:,2:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    _,vec=np.linalg.eigh(f@B@f.swapaxes(1,2))
    C=np.rint((vec.swapaxes(1,2)@f)*SX).astype(np.int64)
    assert np.max(abs(C))<(2**25)
    c=C/SX;tc=c@t
    u=tc[:,0]/np.linalg.norm(tc[:,0],axis=1)[:,None]
    w=np.cross(tc[:,0],tc[:,1]);w/=np.linalg.norm(w,axis=1)[:,None]
    v=np.cross(w,u)
    Q=np.rint(np.stack([u,v,w],axis=1)*WX).astype(np.int64)
    ident=Q@Q.swapaxes(1,2)-np.eye(3,dtype=np.int64)[None]*WX**2
    # Exact integer Frobenius/Gershgorin criterion on squared singular values.
    assert int(abs(ident).sum(axis=2).max())*10**6<WX**2
    q=Q/WX
    M=np.zeros((count,5,5));M[:,:2,:2]=c
    for a,(i,j) in enumerate([(0,0),(0,1),(1,1)]):
        # These products and their sum are exact binary64 from quantized c.
        M[:,2+a,2]=c[:,i,0]*c[:,j,0]
        M[:,2+a,3]=c[:,i,0]*c[:,j,1]+c[:,i,1]*c[:,j,0]
        M[:,2+a,4]=c[:,i,1]*c[:,j,1]
    cov=M[:,2:,2:]@m[:,2:]
    # Any added tangent vector pairs to zero with the true normal.
    M[:,2:,:2]=-cov@t.swapaxes(1,2)@np.linalg.inv(t@t.swapaxes(1,2))
    shape=net.shape
    jc=M[:,None]@net.reshape(count,72,5,3)@q[:,None].swapaxes(-1,-2)
    jcube=jc.reshape(count,2,6,6,5,3)
    # Raw derivative nets are <15 componentwise. At depth <=20 each
    # coefficient has accumulated at most 100 rounded midpoint operations,
    # initial division and at most four one-degree elevations. Absolute raw
    # error is below 2^-37. Five- and three-term dot products of these
    # data cost below 2^-33 times the absolute M row sum in total.
    mag=up(1+abs(M).sum(axis=2))*2.**-32
    J=(down(jc.min(axis=1)-mag[:,:,None]),up(jc.max(axis=1)+mag[:,:,None]))
    rows=[[part(J,i,j) for j in range(3)] for i in range(5)]
    a,b=rows[:2];norm=[]
    for i,j in [(1,2),(2,0),(0,1)]:
        norm.append(minus(mul(a[i],b[j]),mul(a[j],b[i])))
    nz=norm[2];oriented=nz[0]>1e-9
    safe=np.maximum(nz[0],1e-9);nzhi=np.maximum(nz[1],1e-9)
    nz_i=(down(1/nzhi),up(1/safe))
    nx,ny=mul(norm[0],nz_i),mul(norm[1],nz_i)
    nn=plus((1.,1.),plus(square(nx),square(ny)))
    inv=(down(1/up(np.sqrt(nn[1]))),up(1/down(np.sqrt(nn[0]))))
    h=[];g=[]
    for k,(i,j) in enumerate([(0,0),(0,1),(1,1)]):
        L=rows[k+2]
        h.append(mul(plus(L[2],plus(mul(nx,L[0]),mul(ny,L[1]))),inv))
        items=[square(rows[i][d]) if i==j else mul(rows[i][d],rows[j][d]) for d in range(3)]
        g.append(plus(items[0],plus(items[1],items[2])))
    good=oriented.copy()
    # Physical curvature <= curvature after Q times smax(Q)^2/smin(Q).
    # The exact integer norm test above bounds this factor by 1.000003.
    # Both signs use the same positive slack to cover binary rounding of R.
    rr=up(np.float64(4741/5000)*1.000004)
    margin=np.full(len(net),np.inf)
    for sign in (1,-1):
        m=[plus(g[i],scale_pos(h[i] if sign==1 else neg(h[i]),rr)) for i in range(3)]
        off=np.maximum(abs(m[1][0]),abs(m[1][1]))
        det=down(down(m[0][0]*m[2][0])-up(off*off))
        good&=(m[0][0]>0)&(m[2][0]>0)&(det>0)
        margin=np.minimum(margin,np.minimum(det,np.minimum(m[0][0],m[2][0])))
    if np.all(good):return good,np.zeros(count,dtype=int),margin
    scores=[]
    for axis,deg in [(1,1),(2,5),(3,5)]:
        delta=abs(np.diff(jcube,axis=axis)).reshape(count,-1).max(axis=1)
        scores.append(deg*delta)
    return good,np.argmax(scores,axis=0),margin


def solve_chunk(x,ids,budget=15000):
    # Digit 2*axis+side+1 records a bisection. Decisions use intervals;
    # comparison scores merely select the next direction.
    paths=np.zeros(len(x),dtype=np.int64)
    pending=[];visited=0;unresolved=[];levels=[]
    for depth in range(18):
        out=[];idout=[];ppout=[];done=0;min_margin=float('inf')
        for k in range(0,len(x),BATCH):
            sub=x[k:k+BATCH];sl=ids[k:k+BATCH];codes=paths[k:k+BATCH]
            good,axes,margin=classify(sub);visited+=len(good);done+=int(sum(good))
            if np.any(good):min_margin=min(min_margin,float(margin[good].min()))
            for a in range(3):
                use=np.where((~good)&(axes==a))[0]
                if not len(use):continue
                if depth>=17 or visited+2*len(x)>budget:
                    unresolved.extend(zip(sl[use].tolist(),codes[use].tolist()))
                else:
                    cs=subdiv(sub[use],a+1)
                    for side in range(2):
                        out.append(cs[side]);idout.append(sl[use])
                        ppout.append(7*codes[use]+2*a+side+1)
        levels.append([depth,len(x),done,float(min_margin) if done else None])
        if not out:break
        x=np.concatenate(out);ids=np.concatenate(idout);paths=np.concatenate(ppout)
    return visited,levels,unresolved


def solve_segment(p,q,phase):
    nets=np.stack([derivative_net(p),derivative_net(q)],axis=2).reshape(-1,2,6,6,5,3)
    visits=0;levels={};left=[]
    for k in range(0,len(nets),64):
        v,details,unresolved=solve_chunk(nets[k:k+64],np.arange(k,min(k+64,len(nets))))
        visits+=v;left.extend(unresolved)
        for depth,count,good,margin in details:
            a=levels.setdefault(depth,[0,0,None])
            a[0]+=count;a[1]+=good
            if margin is not None:a[2]=min(a[2],margin) if a[2] is not None else margin
    return dict(phase=phase,visited=visits,unresolved=len(left),levels=levels),left


def self_test():
    # Constant control nets encode true tangents and second derivatives of
    # a graph at its origin. They isolate the interval algebra at both signs.
    test=np.zeros((4,2,6,6,5,3))
    for i,k in enumerate([1.0,-1.0,1.070,-1.070]):
        test[i,:,:,:,0,0]=.33;test[i,:,:,:,1,1]=.19
        test[i,:,:,:,2,2]=k*.33**2;test[i,:,:,:,4,2]=k*.19**2
    accept,_,_=classify(test)
    if list(accept)!=[True,True,False,False]:raise ArithmeticError(str(accept))


def main():
    self_test()
    path=next(pathlib.Path('.').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    z=np.load(path);J=z['J'];shard=int(os.environ['FOCAL_GROUP'])
    phases=np.array_split(np.arange(47),8)[shard]
    out=[];all_pending=[];start=time.monotonic()
    for h in phases:
        a,b=obj.control(J[h]),obj.control(J[h+1])
        report,remaining=solve_segment(a,b,int(h))
        out.append(report);all_pending.extend([[int(h),int(i),int(code)] for i,code in remaining])
        print('PHASE',int(h),report['visited'],len(remaining),flush=True)
    ans=dict(group=shard,physical_radius=[4741,5000],phase_segments=phases.tolist(),
        visited=sum(q['visited'] for q in out),unresolved=len(all_pending),
        details=out,seconds=time.monotonic()-start)
    np.savez_compressed('uncertified-cropped-focal-cells-'+str(shard)+'.npz',
        rows=np.array(all_pending,dtype=np.int64).reshape(-1,3))
    with open('cropped-directed-focal-patches-'+str(shard)+'.json','w') as f:json.dump(ans,f)
    print('RESULT '+json.dumps(ans,separators=(',',':')),flush=True)


if __name__=='__main__':main()
