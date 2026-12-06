"""Bound the supremum over the whole direction sphere for the finite physical data of every pair."""
import json,math,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=100
R=.463;S=1000000
MAXITER=42
def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):return x/np.maximum(norm(x)[...,None],1e-40)
def dot(a,b):return np.sum(a*b,axis=-1)
def objective(w,d,n,m,kind):
    # kind 1 or 2 uses the exact signed one of the two normal directions.
    val=dot(w,d);grad=d-val[:,None]*w
    cusp=np.zeros(len(w))
    for i,y in enumerate((n,m),1):
        z=dot(w,y);v=y-z[:,None]*w;s=norm(v)
        sep=np.arctan2(abs(z),s)
        val+=R*(sep-abs(z))
        g=np.zeros_like(grad)
        coincident=(kind==i)|(s<1e-12)
        use=~coincident
        g[use]=R*np.sign(z[use])[:,None]*(1/np.maximum(s[use],1e-30)-1)[:,None]*v[use]
        grad+=g;cusp+=coincident*R
    gn=norm(grad)
    grad*=np.maximum(0,1-cusp/np.maximum(gn,1e-20))[:,None]
    return val,grad
def choose(d,n,m,U,w0,target):
    nn=len(d);z=np.zeros(nn,dtype=np.int8)
    rat=U+target;lam=rat-np.pi*R
    assert lam.min()>0
    w=unit(d);v,g=objective(w,d,n,m,z)
    best=w.copy();bv=v.copy();bk=z.copy()
    upper=np.full(nn,np.inf);uw=w.copy();uk=z.copy()
    def take(ww,kk):
        nonlocal bv,bk,best,upper,uw,uk
        vv,gg=objective(ww,d,n,m,kk)
        better=vv>bv
        best[better]=ww[better];bv[better]=vv[better];bk[better]=kk[better]
        inside=dot(ww,d)>=rat-(np.pi-2)*R+1e-12
        up=vv+dot(gg,gg)/(2*lam)
        improve=inside&(up<upper)
        upper[improve]=up[improve];uw[improve]=ww[improve];uk[improve]=kk[improve]
        return vv,gg
    take(w,z)
    for i,V in enumerate((n,m),1):
        vv=V*np.where(dot(V,d)>=0,1,-1)[:,None]
        take(vv,np.full(nn,i,dtype=np.int8))
    take(w0,z)
    w=best.copy();kind=bk.copy()
    for _ in range(MAXITER):
        val,g=take(w,kind);gn=norm(g)
        if np.max(gn)<1e-10:break
        step=np.minimum(.35,.55/np.maximum(norm(d),1e-8))*np.ones(nn)
        chosen=w.copy();kind0=kind.copy();base=val.copy()
        for _ in range(10):
            ww=unit(w+step[:,None]*g)
            vv,gg=take(ww,z)
            yes=vv>base+1e-15
            chosen[yes]=ww[yes];kind0[yes]=0;base[yes]=vv[yes]
            step*=.32
        w=chosen;kind=kind0
    return bv,best,bk,upper,uw,uk
def A(x):
    num,den=float(x).as_integer_ratio()
    return arb(num)/den
def arnorm(v):
    q=sum(k**2 for k in v);l=q.lower();h=q.upper()
    if h<=0:return arb(0)
    return (l.sqrt() if l>0 else arb(0)).union(h.sqrt())
def arunit(v):
    l=arnorm(v);return [k/l for k in v]
def ard(a,b):return sum(k*j for k,j in zip(a,b))
def arsub(a,b):return [i-j for i,j in zip(a,b)]
def ardot_scale(a,s,b):return [i-s*j for i,j in zip(a,b)]
def arbitrary_direction(vec,kind,n,m):
    if kind:
        ref=n if kind==1 else m
        v=[A(x) for x in vec]
        return ref if ard(ref,v)>0 else [-x for x in ref]
    return arunit([A(z) for z in vec])
def verified_pair(d,n,m,U,target,vec,kind,check=True):
    rr=arb(463)/1000;w=arbitrary_direction(vec,kind,n,m)
    dw=ard(d,w);value=dw
    grad=ardot_scale(d,dw,w);remove=arb(0)
    for i,N in enumerate((n,m),1):
        if kind==i:
            value+=rr*(arb.pi()/2-1);remove+=rr;continue
        a=ard(w,N);v=ardot_scale(N,a,w);s=arnorm(v)
        if not s>0 or not s.is_finite():
            if not check:return None
            return False,'overlapping normal',None
        # Positive s is the spherical sine. abs(a)/s avoids a non-directed asin rounding near its pole.
        value+=rr*((abs(a)/s).atan()-abs(a))
        factor=rr*a*abs(a)/(s*(1+s))
        grad=[x+factor*z for x,z in zip(grad,v)]
    if not check:return value
    if dw<target-(arb.pi()-2)*rr:
        return False,'outside cap',float(value.upper())
    gn=(arnorm(grad)-remove).max(0)
    upper=value+gn**2/(2*(target-arb.pi()*rr))
    return bool(dw>=target-(arb.pi()-2)*rr and upper<target),'gradient',float(upper.upper())
def main(src,out,name):
    out.mkdir(exist_ok=True,parents=True)
    with np.load(src) as data:
        X=data['P']@data['A'].T+data['pole'];N=unit(data['N']@data['A'].T)
        Y=data['Y'];M=unit(data['M']);U=data['U'];ray=data['tangent_ray']
        earlier=float(data['all_gates'][-1].max())
    integerX=np.rint(X*S).astype(np.int64);integerY=np.rint(Y*S).astype(np.int64)
    diff=integerX[:,None,:]-integerY[None,:,:]
    length2=np.sum(diff*diff,axis=2)
    # Each rounded binary64 coordinate is checked against its representative's unit-wide enclosure.
    for p,ip in [(X,integerX),(Y,integerY)]:
        for coord,ic in zip(p.ravel(),ip.ravel()):assert abs(A(coord)*S-int(ic))<1
    priced=np.floor(U*S).astype(np.int64)-2
    # U is positive, <10; integer pricing differs by much more than binary64 rounding of U*1e6.
    assert U.min()>np.pi*R and U.max()<10
    extra=int(math.ceil((math.pi-2)*R*S))+2;assert arb(extra)>= (arb.pi()-2)*arb(463)/1000*S
    initial=int(math.floor(earlier*S))-5
    allowed=priced+initial-extra-5
    support=(allowed<=0)|(length2>=allowed*allowed)
    ids=np.column_stack(np.nonzero(support));i,j=ids.T
    dirs=unit(ray[i,j]);d=X[i]-Y[j]
    actual=[];vec=[];kind=[];bound=[];uvec=[];uk=[]
    for l in range(0,len(i),4096):
        sl=slice(l,l+4096)
        found=choose(d[sl],N[i[sl]],M[j[sl]],U[i[sl],j[sl]],dirs[sl],initial/S)
        for dest,ret in zip((actual,vec,kind,bound,uvec,uk),found):dest.append(ret)
    bv,w,k,bu,uw,uk=map(np.concatenate,(actual,vec,kind,bound,uvec,uk))
    peak=bv-U[i,j];ii=int(np.argmax(peak));raysummary=dict(pair=list(map(int,ids[ii])),value=float(peak[ii]),direction=w[ii].tolist())
    print('FULL_DIRECTION_NUMERIC_MAX',name,len(ids),earlier,raysummary,flush=True)
    AX=[[A(z) for z in row] for row in X];AY=[[A(z) for z in row] for row in Y]
    AN=[arunit([A(z) for z in row]) for row in N];AM=[arunit([A(z) for z in row]) for row in M]
    di=arsub(AX[i[ii]],AY[j[ii]])
    lower=verified_pair(di,AN[i[ii]],AM[j[ii]],A(U[i[ii],j[ii]]),arb(0),w[ii],k[ii],False)
    assert lower is not None
    low=lower-A(U[i[ii],j[ii]])
    lowmicro=int(math.floor(float(low.lower())*S))-2
    assert arb(lowmicro)/S<low
    target_micro=int(math.ceil(float(peak[ii])*S))+110
    assert target_micro>initial
    cutoff=priced+target_micro-extra-5
    active=np.where((cutoff[i,j]<=0)|(length2[i,j]>=cutoff[i,j]**2))[0]
    bad=[];counts=[0,0,0];records=[]
    for k0 in active:
        ip,jp=i[k0],j[k0];df=arsub(AX[ip],AY[jp]);T=A(U[ip,jp])+arb(target_micro)/S
        if arnorm(df)+(arb.pi()-2)*arb(463)/1000<T:counts[0]+=1;continue
        ok,reason,bound=verified_pair(df,AN[ip],AM[jp],A(U[ip,jp]),T,uw[k0],uk[k0])
        if not ok:
            h=unit(np.asarray([X[ip]-Y[jp]]))[0]
            ok,reason,bound=verified_pair(df,AN[ip],AM[jp],A(U[ip,jp]),T,h,0)
        if ok:counts[1]+=1
        else:
            bad.append([int(ip),int(jp),reason,bound]);counts[2]+=1
            records.append([int(ip),int(jp),*map(float,uw[k0]),int(uk[k0])])
    dataout=dict(name=name,total=int(U.size),target_micro=target_micro,lower_micro=lowmicro,
                 triangle_pass=int(U.size-len(active)),counts=counts,remaining=bad,peak=raysummary,
                 previous_finite_ray_peak=earlier)
    (out/'summary.json').write_text(json.dumps(dataout,separators=(',',':')))
    np.savez_compressed(out/'actual-best-directions.npz',indices=ids,w=w,primal=peak,supergradient_w=uw,
                        supergradient_kind=uk,open_records=np.array(records))
    print('ARBITRARY_PROJECTION_CERTIFICATE',name,lowmicro,target_micro,counts,len(bad),
          'first_unresolved',bad[:3],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
