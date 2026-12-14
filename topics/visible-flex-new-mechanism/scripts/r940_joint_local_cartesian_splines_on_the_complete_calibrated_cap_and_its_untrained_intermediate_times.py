"""Local C2 angular/radial physical increments on the entire calibrated phase.

The exact original active physical layers remain in the inputs. New increments
use reflected cubic splines and regular polar jets. Fitting nodes and spatial
check nodes differ, as do the selected and intermediate times.
"""
from r940_optimize_one_smooth_comparison_with_the_complete_real_cap_positions_and_verify_intermediate_clock_values import *
from scipy.sparse import csr_matrix,kron,hstack,vstack,block_diag


def angular(phi,n,signs):
    scale=2*n/np.pi
    t=phi*scale
    out=[np.zeros((len(t),n+1)) for i in range(3)]
    for k in range(-2,n+3):
        d=t-k;a=abs(d);s=np.sign(d);b=np.maximum(2-a,0.)
        val=np.where(a<=1,2./3.-d*d+.5*a**3,b**3/6)
        der=np.where(a<=1,-2*d+1.5*d*a,-.5*s*b*b)*scale
        dd=np.where(a<=1,-2+3*a,b)*scale**2
        j=k;factor=1
        if j<0:j=-j;factor*=signs[0]
        if j>n:j=2*n-j;factor*=signs[1]
        if (j==0 and signs[0]<0) or (j==n and signs[1]<0):continue
        for ar,v in zip(out,(val,der,dd)):ar[:,j]+=factor*v
    good=np.any(abs(out[0])+abs(out[1])+abs(out[2])>1.e-13,axis=0)
    return [csr_matrix(v[:,good]) for v in out]


def construct(D,nang):
    rad,tr,modes,unused=layout(D,2)
    vv=np.asarray(D.N.v);phi=D.N.phi
    npt=len(vv)*len(phi);r=np.repeat(vv,len(phi));z=1-r
    W=np.repeat(np.asarray(D.lam).ravel(),len(phi));L=float(np.asarray(D.N.L).ravel()[0])
    ce,dc,dd=smooth_cut(z,.04,.11)
    mats=[]
    comb=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    for c,signs in enumerate(((1,-1),(-1,1),(1,1))):
        az=angular(phi,nang,signs)
        pack=[]
        for nv,na in comb:
            z0=kron(csr_matrix(rad[nv]),az[na],format='csr')
            extra=[]
            for cc,k,p in modes:
                if cc!=c:continue
                val=z**p;first=p*z**(p-1) if p else np.zeros_like(z)
                second=p*(p-1)*z**(p-2) if p>=2 else np.zeros_like(z)
                rz=(val*ce,-first*ce-val*dc,second*ce+2*first*dc+val*dd)[nv]
                azimuth=np.tile(tr[c][na][:,k],len(vv))
                extra.append(csr_matrix((rz*azimuth)[:,None]))
            z0=hstack([z0]+extra,format='csr')
            pack.append(z0.multiply((1/(L**nv*W**na))[:,None]).tocsr())
        mats.append(pack)
    return mats


def mul(A,v):
    return A.multiply(np.asarray(v).ravel()[:,None]).tocsr()


def optimize(Y,model,D,ops,reg,lp):
    a0,b0,c0=model[:3]
    q0=np.sqrt(a0);gamma=b0/a0;q1=np.sqrt(c0-b0*gamma)
    p=Y[1]/q0;q=(Y[2]-Y[1]*gamma)/q1
    e0,e1,e2=dot(p,p)-1,np.sqrt(2)*dot(p,q),dot(q,q)-1
    e=abs((e0+e2)/2)+np.hypot((e0-e2)/2,e1/np.sqrt(2))
    ii,jj=np.indices(e.shape);keep=np.flatnonzero(((ii%2==0)&(jj%2==0)).ravel())
    weights=np.sqrt(model[7].ravel()[keep])
    w=weights*np.sqrt(1+np.minimum(e.ravel()[keep]/70e-6,15)**lp)
    arrays=[[],[],[]];rough=[[],[],[]]
    Gi=raw_model(Y,D);norm=np.cross(Y[2],Y[1],axis=0);norm/=np.sqrt(dot(norm,norm))
    a,b,c=[dot(norm,z) for z in Y[3:]]
    ee,ff,gg=Gi[:3];ve=np.sqrt(ee);sg=ff/ee;we=np.sqrt(gg-ff*sg)
    ka=a/ee;kb=(b-a*sg)/(ve*we);kc=(c-2*sg*b+sg*sg*a)/we**2
    ang=.5*np.arctan2(2*kb,ka-kc)
    focal=[]
    for s in (ang,ang+np.pi/2):
        u=np.cos(s)/ve-sg*np.sin(s)/we;v=np.sin(s)/we
        kk=a*u*u+2*b*u*v+c*v*v
        ids=np.flatnonzero((abs(kk)*.29867>.993).ravel())
        focal.append((u,v,kk,ids,[]))
    for j,pack in enumerate(ops):
        P,X,T,XX,XT,TT=[a[keep] for a in pack]
        ix=lambda x:np.asarray(x).ravel()[keep]
        A=mul(X,1/ix(q0));B=mul(T-mul(X,ix(gamma)),1/ix(q1))
        arrays[0].append(mul(A,2*ix(p[j])))
        arrays[1].append(mul(B,np.sqrt(2)*ix(p[j]))+mul(A,np.sqrt(2)*ix(q[j])))
        arrays[2].append(mul(B,2*ix(q[j])))
        h=[U-mul(X,ix(v[0]))-mul(T,ix(v[1])) for U,v in zip((XX,XT,TT),model[5])]
        Pxx=mul(h[0],1/ix(q0**2))
        Pxt=mul(h[1]-mul(h[0],ix(gamma)),1/ix(q0*q1))
        Ptt=mul(h[2]-mul(h[1],2*ix(gamma))+mul(h[0],ix(gamma**2)),1/ix(q1**2))
        rough[j]=vstack([mul(Pxx,reg*weights),mul(Pxt,reg*weights),mul(Ptt,reg*weights)],format='csr')
        for u,v,kk,ids,cols in focal:
            take=lambda a:a.ravel()[ids]
            if not len(ids):continue
            Xp,Tp=pack[1][ids],pack[2][ids]
            h=[U[ids]-mul(Xp,take(ch[0]))-mul(Tp,take(ch[1])) for U,ch in zip(pack[3:],Gi[5])]
            HH=mul(h[0],take(u*u))+mul(h[1],take(2*u*v))+mul(h[2],take(v*v))
            tt=Y[1,j]*u+Y[2,j]*v
            cols.append(mul(HH,take(norm[j]))-mul(mul(Xp,take(u))+mul(Tp,take(v)),take(2*kk*tt)))
    M=vstack([mul(hstack(zz,format='csr'),w) for zz in arrays],format='csr')
    rhs=np.concatenate([w*y.ravel()[keep] for y in (e0,e1,e2)])
    RR=block_diag(rough,format='csr');H=(M.T@M+RR.T@RR).tocsc()
    g=-(M.T@rhs)
    for u,v,kk,ids,cols in focal:
        if not cols:continue
        ww=.006*np.sqrt(model[7].ravel()[ids]);J=mul(hstack(cols,format='csr'),ww)
        dy=ww*(kk.ravel()[ids]-np.sign(kk.ravel()[ids])*.993/.29867)
        H+=J.T@J;g-=J.T@dy
    s=1/np.maximum(np.sqrt(H.diagonal()),1e-12)
    DD=diags(s,format='csc');H=(DD@H@DD).tocsc()+diags(np.full(len(s),1e-10))
    coeff=s*splu(H).solve(s*g)
    change=np.zeros_like(Y)
    pos=0
    for c,pack in enumerate(ops):
        n=pack[0].shape[1]
        for j,T in enumerate(pack):change[j,c]=(T@coeff[pos:pos+n]).reshape(ee.shape)
        pos+=n
    return change,coeff


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    D=Domain(setup,setup.sites,160,4);V=basis(D,old,False)
    coarse=np.array([0,18,36,53,71,89,106,124,142])
    clock=np.sort(np.r_[coarse,(coarse[:-1]+coarse[1:])//2])
    shapes={}
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in clock:shapes[j]=Y.copy()
    rawmid=shapes[142].copy()
    _,inp=calibrated(rawmid,shapes[0],D)
    rawmid*=inp['scale']
    base={j:calibrated(shapes[j],rawmid,D)[0] for j in clock}
    del shapes
    original=raw_model(base[142],D)
    m=int(sys.argv[6]);lay=construct(D,m)
    physical=[base[j].copy() for j in coarse]
    coeff=[np.zeros(sum(pack[0].shape[1] for pack in lay)) for j in coarse]
    prices=[]
    for outer in range(3):
        model=center(original,physical)
        for i,(j,Y) in enumerate(zip(coarse,physical)):
            p0=shape(Y,base[142],model,D)
            d,v=optimize(Y,model,D,lay,.00045,2 if outer else 1)
            if j==142:d=.5*(d+swap(d))
            opts=[]
            for h in (1.,.5,.25,.125,.0625,0.):
                p=shape(Y+h*d,base[142],model,D)
                if p['focus']<=max(.9997,p0['focus']+.00003):
                    opts.append((p['max_ppm']+.25*p['rms_ppm'],h,p))
            score,h,pr=min(opts,key=lambda z:z[0]) if opts else (0.,0.,p0)
            physical[i]=Y+h*d;coeff[i]+=h*v
        fresh=center(original,physical)
        tab=[shape(Y,base[142],fresh,D) for Y in physical]
        print('LOCAL_STAGE',outer,'max',max(p['max_ppm'] for p in tab),
              'focus',max(p['focus'] for p in tab),flush=True)
    # The fixed finite smooth center iteration on the final selected true physical
    # fields is the same tensor at every independent intermediate time.
    model=center(original,physical)
    for j in clock:
        i=int(np.searchsorted(coarse,j,side='right')-1)
        if j==coarse[i]:Y=physical[i]
        else:
            t=float((j-coarse[i])/(coarse[i+1]-coarse[i]))
            # Blend spatial displacement jets in the fixed material chart.
            d0=physical[i]-base[coarse[i]];d1=physical[i+1]-base[coarse[i+1]]
            Y=base[j]+(1-t)*d0+t*d1
        record=shape(Y,base[142],model,D)
        record.update(node=int(j),used=bool(j in coarse),
                      change=float(np.sqrt(dot(Y[0]-base[j][0],Y[0]-base[j][0])).max()))
        prices.append(record)
        print('LOCAL_CAP',json.dumps(record,default=int),flush=True)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(dict(
        coarse=coarse.tolist(),modes=m,prices=prices,coefficients=[v.tolist() for v in coeff]),default=int))

if __name__=='__main__':main()
