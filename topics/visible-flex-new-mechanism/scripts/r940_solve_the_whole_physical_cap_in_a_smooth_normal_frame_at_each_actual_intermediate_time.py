"""Fit a physical log-radius and two tangential displacements at each actual pose.

The comparison tensor is formed once. Position increments are evaluated in
a regular normal approximation and two stereographic tangential generators.
Each intermediate pose uses its own metric and derivative, without blending
the fitted displacements from the two neighboring times.
"""
from r940_joint_local_cartesian_splines_on_the_complete_calibrated_cap_and_its_untrained_intermediate_times import *

def prod(a,b):
    return np.asarray([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
       a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
       a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
       a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])

def powj(a,k):
    w=a[0];f=k*w**(k-1);g=k*(k-1)*w**(k-2)
    return np.asarray([w**k,f*a[1],f*a[2],f*a[3]+g*a[1]**2,
                       f*a[4]+g*a[1]*a[2],f*a[5]+g*a[2]**2])

def cutoff(D,lo,hi,pole=False):
    v=D.N.v[:,None]+0.*D.N.phi
    a,d,dd=smooth_cut(1-v if pole else v,lo,hi)
    zero=0.*a;L=D.N.L
    return np.asarray([a,(-d if pole else d)/L,zero,dd/L**2,zero,zero])

def frames(Y,D):
    x,y,z=Y[:,0].copy(),Y[:,1].copy(),Y[:,2].copy();z[0]-=.70
    r=powj(prod(x,x)+prod(y,y)+prod(z,z),.5)
    inv=powj(r+z,-1)
    xy=-prod(prod(x,y),inv)
    e1=[r-prod(prod(x,x),inv),xy,-x]
    e2=[xy,r-prod(prod(y,y),inv),-y]
    normal=np.cross(Y[2],Y[1],axis=0);normal/=np.sqrt(dot(normal,normal))
    X=np.asarray([x[0],y[0],z[0]])
    support=dot(X,normal)
    if support.min()<=0:raise ValueError('nonpositive physical support')
    goal=normal*r[0]**2/support
    # The original motion is spatially C2. Interpolate the normal field
    # by a genuine C2 tensor spline before taking second derivatives.
    # Mirror the samples to enforce the exact component parity.
    v=D.N.v;ph=D.N.phi
    j=np.unique(np.r_[np.arange(0,len(v),4),len(v)-1])
    i=np.unique(np.r_[np.arange(0,len(ph),2),len(ph)-1])
    ang=ph[i];fullang=np.r_[ang,np.pi-ang[-2::-1],np.pi+ang[1:],2*np.pi-ang[-2::-1]]
    pole=cutoff(D,.025,.075,True)
    one=np.zeros_like(pole);one[0]=1.
    waist=one-cutoff(D,.00005,.0003)
    e3=[]
    for k,(ls,rs) in enumerate(((1,-1),(-1,1),(1,1))):
        V=goal[k][np.ix_(j,i)]
        V=V.copy()
        if ls<0:V[:,0]=0.
        if rs<0:V[:,-1]=0.
        half=np.c_[V,rs*V[:,-2::-1]]
        extended=np.c_[half[:,:-1],(ls*rs)*half]
        extended[:,-1]=extended[:,0]
        rspl=CubicSpline(v[j],extended,axis=0)
        az=[CubicSpline(fullang,rspl(v,nv),axis=1,bc_type='periodic') for nv in range(3)]
        # Evaluate in the base coordinates and divide true partials by the
        # standard tangent scales only after evaluating each derivative.
        sm=np.array([az[a](ph,b)/(D.N.L**a*D.lam**b)
                     for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        e3.append(prod(sm,one-pole)+prod((x,y,z)[k],pole))
    return [[prod(f,waist) for f in v] for v in (e1,e2,e3)]


def multiply_basis(P,s):
    return [mul(P[0],s[0]),
       mul(P[1],s[0])+mul(P[0],s[1]),
       mul(P[2],s[0])+mul(P[0],s[2]),
       mul(P[3],s[0])+mul(P[1],2*s[1])+mul(P[0],s[3]),
       mul(P[4],s[0])+mul(P[1],s[2])+mul(P[2],s[1])+mul(P[0],s[4]),
       mul(P[5],s[0])+mul(P[2],2*s[2])+mul(P[0],s[5])]

def framed_ops(Y,D,ordinary):
    fr=frames(Y,D);out=[]
    for c in range(3):
        packs=[multiply_basis(P,v[c]) for P,v in zip(ordinary,fr)]
        out.append([hstack([u[j] for u in packs],format='csr') for j in range(6)])
    return out

def optimize_frame(Y,model,D,ops,reg,lp):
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
        tight=1+2*np.maximum(0.,(.29867*(abs(ka+kc)/2+np.hypot((ka-kc)/2,kb)).ravel()[keep]-.975)/.025)**2
        rough[j]=vstack([mul(Pxx,reg*weights*tight),mul(Pxt,reg*weights*tight),mul(Ptt,reg*weights*tight)],format='csr')
    M=vstack([mul(sum(zz),w) for zz in arrays],format='csr')
    rhs=np.concatenate([w*y.ravel()[keep] for y in (e0,e1,e2)])
    RR=vstack(rough,format='csr');H=(M.T@M+RR.T@RR).tocsc()
    g=-(M.T@rhs)
    # Use a positive floor in the linear solve. The physical line step below
    # also records an independent covariant bound for every substep.
    s=1/np.maximum(np.sqrt(H.diagonal()),1e-12)
    DD=diags(s,format='csc');H=(DD@H@DD).tocsc()+diags(np.full(len(s),1e-10))
    coeff=s*splu(H).solve(s*g)
    change=np.zeros_like(Y)
    for c,pack in enumerate(ops):
        for j,T in enumerate(pack):change[j,c]=(T@coeff).reshape(ee.shape)
    return change,coeff



def tube_step(Y,delta,D,R=.29867):
    Gi=raw_model(Y,D)
    a,b,d=Gi[:3];s=b/a;e=d-b*s
    N=np.cross(Y[2],Y[1],axis=0);N/=np.sqrt(dot(N,N))
    k0,k1,k2=[dot(N,J) for J in Y[3:]]
    k0a=k0/a;k1a=(k1-s*k0)/np.sqrt(a*e);k2a=(k2-2*s*k1+s*s*k0)/e
    k=R*(abs(k0a+k2a)/2+np.hypot((k0a-k2a)/2,k1a))
    p,q=delta[1]/np.sqrt(a),(delta[2]-s*delta[1])/np.sqrt(e)
    alpha=np.sqrt(dot(p,p)+dot(q,q))
    H=[U-C[0]*delta[1]-C[1]*delta[2] for U,C in zip(delta[3:],Gi[5])]
    H0=H[0]/a;H1=(H[1]-s*H[0])/np.sqrt(a*e)
    H2=(H[2]-2*s*H[1]+s*s*H[0])/e
    beta=np.sqrt(dot(H0,H0)+2*dot(H1,H1)+dot(H2,H2))
    return float(np.min(np.maximum(0.,1-k-1.e-7)/np.maximum(R*beta+2*alpha,1.e-14)))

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
    original=raw_model(base[142],D);model=center(original,[base[j] for j in coarse])
    m=int(sys.argv[6]);lay=construct(D,m)
    rows=[]
    for j in (0,44,71,97,115,142):
        Y=base[j].copy()
        start=shape(Y,base[142],model,D)
        for s in range(3):
            ops=framed_ops(Y,D,lay)
            d,v=optimize_frame(Y,model,D,ops,.00036,2)
            if j==142:d=.5*(d+swap(d))
            del ops
            safety=tube_step(Y,d,D)
            tests=[(h,shape(Y+h*d,base[142],model,D)) for h in
                   (0.,min(.8,.99*safety),.25,.5,.8)]
            # A smooth pose-dependent choice among these candidate positions.
            # All summands are collinear in the same displacement field.
            P=np.asarray([p['max_ppm']+.2*p['rms_ppm']+8.e4*max(0.,p['focus']-.99975) for h,p in tests])
            w=np.exp(-(P-P.min())/1.5);w/=w.sum()
            hh=sum(a*h for a,(h,p) in zip(w,tests))
            Y+=hh*d;out=shape(Y,base[142],model,D)
            rec=dict(node=j,iteration=s,reg=.00036,alpha=hh,cert_step_sampled=safety,
                     minfocus=min(p['focus'] for h,p in tests),initial=start,actual=out)
            print('FRAME_CAP',json.dumps(rec,default=int),flush=True);rows.append(rec)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(rows,default=int))
if __name__=='__main__':main()
