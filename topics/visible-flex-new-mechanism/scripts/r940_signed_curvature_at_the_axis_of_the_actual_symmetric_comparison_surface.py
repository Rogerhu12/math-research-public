"""Axis displacement forced by the signed turn of the new physical waist."""
import ctypes,inspect
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as p
from r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change import (
    d,m,s,g,c,q,sys,Path,A,one,zero,Counter,report,json,hashlib,np,mp,time,start,Poly,add)


import os,zipfile,subprocess
def read_map(x,knots):
    m=40
    operators=c.operators(knots,m,False)
    for u in operators:
        assert np.max(np.diff(u.indptr))<=1 and np.all(abs(u.data)==1.)
    X,Y,Z=[(u@x[:-3]).reshape(len(knots)+2,m+3) for u in operators]
    assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[-1]==0.
    source=inspect.getsource(c.local_coefficients)
    source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
    source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
    env=dict(vars(c));exec(source,env)
    R=env['read_radial'](c.cfg,knots)
    assert R.nrows()==612 and R.ncols()==len(knots)+2
    return [R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in u]) for u in (X,Y,Z)],[c.exact(v)/q.scale for v in x[-3:]]

def material(j,field):
    table,tail=field
    ix=j//6
    W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
    H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
    data=[]
    for R in table:
        B=c.Matrix([[R[k,a] for a in range(ix,ix+4)] for k in range(612)])
        data.append([Poly(v) for v in (B*H).tolist()])
    # The symmetric middle has no anisotropic polar coefficient.
    for k in range(102):
        for r in range(6):
            data[2][6*k+r]+=tail[0]*s.polar[0][k][r]+tail[1]*s.polar[1][k][r]
    return data



def trace(change,N):
    ans=[]
    for j in range(240):
        F=p.quartics(p.full(j),j,0)[2]
        X=F[0][0]
        Y=add(F[-1][-1],[z[:6] for z in material(j,change)])
        if j==0:
            origin=X[0][0](-one)
            assert Y[1][0].derivative()(-one)>0
        u,v=[a[0].derivative() for a in Y[:2]]
        B=[a[0]-2*a[1]+a[2] for a in Y[:2]]
        P=u*v.derivative()-v*u.derivative()
        Q=u*B[1]-v*B[0]
        M=u*u+v*v
        Z=Y[2][1]-Y[2][0]
        for i in range(N):
            x=(A(2*i+1-N)+c.unit)/N
            speed=M(x).sqrt()
            assert speed>0 and abs(Z(x))>0
            length=2*q.scale*speed/N
            sign=1 if P(x)>0 else -1 if P(x)<0 else 0
            K=4*P(x)*Q(x)/(5*M(x)**2*Z(x)**2*q.scale**2)
            ans.append((length,sign,K))
        yield j,list(ans),q.scale*(origin-X[0][0](one))
        ans=[]
        if j%30==29:report('TRACE',j=j,elapsed=time.monotonic()-start)

def forward(data,R,positive):
    alpha=zero
    total=zero
    cap=zero
    held=zero
    best=None
    for j,row,drop in data:
        for length,sign,K in row:
            ell=length.upper()
            total+=ell
            if not 2*total<A.pi()*R:return best
            if sign<0 and (K>0 or (not positive and K<0)):
                cap+=ell*alpha.sin()
                held+=length
            else:
                beta=alpha+ell/R
                cap+=R*(alpha.cos()-beta.cos())
                alpha=beta
        delta=(drop-cap)/2
        if best is None or delta.lower()>best[0]:
            best=(delta.lower(),dict(index=j,drop=str(drop),limit=str(cap),
                withheld=str(held),arc_upper=str(total),half_gap=str(delta),
                passed=[i for i in [1,10,100,500,780,1000,1500,1750,2000,2500,5000,10000,15000,20000] if delta>A(i)/10**6]))
    return best

def peak(lo,hi,f):
    left=lo.lower()
    right=hi.upper()
    assert left<=right
    return f(left.union(right)).upper()

def axial(data,R):
    seq=[r for _,row,_ in data for r in row]
    lo=[];hi=[];dx=[]
    for length,sign,K in seq:
        a=-one/R if not (sign>0 and abs(K)>0) else R*abs(K)
        b=one/R if not (sign<0 and abs(K)>0) else -R*abs(K)
        dx.append(length)
        lo.append((length*a).lower());hi.append((length*b).upper())
    L=sum(dx)
    assert L/R<2*A.pi()
    upper=zero
    l=r=zero
    bl=A.pi()/2-sum(hi)
    br=A.pi()/2-sum(lo)
    for a,b,d0 in zip(lo,hi,dx):
        left=max(l.lower(),bl.lower())+min(zero,a)
        right=min(r.upper(),br.upper())+max(zero,b)
        val=peak(left,right,lambda x:A(2).sqrt()*(x-A.pi()/4).sin())
        upper+=(d0*val).upper()
        l+=a;r+=b;bl+=b;br+=a
    report('AXIAL',R=str(R),length=str(L),upper=str(upper),
           total=[str(sum(lo)),str(sum(hi))],sign=Counter(z[1] for z in seq))
    return str(upper)

def main():
    p.initialize(sys.argv[4])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    knots=[c.cfg['fine'][i] for i in sorted(set(ids+list(range(0,17))+list(range(69,81))))]
    with np.load('target-surface.npz',allow_pickle=False) as z:
        x=z['y']
        assert z['angular']==40 and np.array_equal(knots,z['knots'])
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='b6c9a8a0668f06c97b0c0ddd53d9c81f383aef1b45c20c374608850a6d3cb933'
    change=read_map(x,knots)

    data=list(trace(change,32))
    output=[]
    for r in ['.298645','.29866','.298','.29']:
        for pos in [False,True]:
            best=forward(data,A(r),pos)[1]
            report('DROP',R=r,positive=pos,**best)
            output.append([r,pos,best])
    for r in ['.298645','.29866','.298','.29']:
        output.append([r,axial(data,A(r))])
    Path('axis-turning.json').write_text(json.dumps(output))

if __name__=='__main__':main()
