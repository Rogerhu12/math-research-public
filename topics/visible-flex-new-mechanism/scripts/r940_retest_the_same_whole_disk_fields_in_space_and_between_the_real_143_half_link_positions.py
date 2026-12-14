"""Retest the same actual shell fields on a different angular/radial grid.

Frame interpolation nodes, polar profiles and physical coefficients are
frozen at the fitting resolution. Between stored knots use the original
moving physical body plus an interpolation of endpoint position fields.
A continuous scalar chosen on the training grid can limit that correction.
"""
from r940_fit_all_spectral_directions_on_the_full_physical_disk_to_a_center_of_seventy_two_positions import *

def evaluate_frames(Y,D,fine,H):
    x,y,z=fine[:,0].copy(),fine[:,1].copy(),fine[:,2].copy();z[0]-=.70
    r=powj(prod(x,x)+prod(y,y)+prod(z,z),.5)
    inv=powj(r+z,-1)
    xy=-prod(prod(x,y),inv)
    e1=[r-prod(prod(x,x),inv),xy,-x]
    e2=[xy,r-prod(prod(y,y),inv),-y]
    normal=np.cross(Y[2],Y[1],axis=0);normal/=np.sqrt(dot(normal,normal))
    X=Y[0].copy();X[2]-=.70
    support=dot(X,normal)
    if support.min()<=0:raise ValueError('nonpositive physical support')
    goal=normal*dot(X,X)/support
    # The original motion is spatially C2. Interpolate the normal field
    # by a genuine C2 tensor spline before taking second derivatives.
    # Mirror the samples to enforce the exact component parity.
    v=D.N.v;ph=D.N.phi
    j=np.unique(np.r_[np.arange(0,len(v),4),len(v)-1])
    i=np.unique(np.r_[np.arange(0,len(ph),2),len(ph)-1])
    ang=ph[i];fullang=np.r_[ang,np.pi-ang[-2::-1],np.pi+ang[1:],2*np.pi-ang[-2::-1]]
    pole=cutoff(H,.025,.075,True)
    one=np.zeros_like(pole);one[0]=1.
    waist=one-cutoff(H,.00005,.0003)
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
        az=[CubicSpline(fullang,rspl(H.N.v,nv),axis=1,bc_type='periodic') for nv in range(3)]
        # Evaluate in the base coordinates and divide true partials by the
        # standard tangent scales only after evaluating each derivative.
        sm=np.array([az[a](H.N.phi,b)/(H.N.L**a*H.lam**b)
                     for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        e3.append(prod(sm,one-pole)+prod((x,y,z)[k],pole))
    return [[prod(f,waist) for f in v] for v in (e1,e2,e3)]


def apply_fine(Y,D,Z,H,layout,boundary,coef):
    sizes=[part[0].shape[1] for part in list(layout)+list(boundary)]
    blocks=np.split(coef,np.cumsum(sizes)[:-1])
    frames=evaluate_frames(Y,D,Z,H)
    shape=Z[0,0].shape
    def field(op,c):
        return np.array([(B@c).reshape(shape) for B in op])
    scalars=[field(op,c) for op,c in zip(layout,blocks[:3])]
    return np.stack([sum(prod(u,V[k]) for u,V in zip(scalars,frames))+
                      field(boundary[k],blocks[k+3]) for k in range(3)],axis=1)

def center_from_array(ref,A):
    e,f,g=ref[:3];b=f/e;w=g-b*f
    out=np.empty((3,A.shape[2]))
    for k in range(0,A.shape[2],480):
        R=np.asarray(A[:,:,k:k+480],dtype=np.float64).transpose(2,0,1);T=R[:,:,0];Z=R[:,:,1:]
        v=Z.mean(axis=1);delta=.08
        def envelope(v,heat,derivative):
            d=v[:,None,:]-Z
            r=np.sqrt((d*d).sum(axis=2)+delta**2)
            u=r+T;l=r-T
            def smooth(z):
                h=z.max(axis=1)
                s=np.exp((z-h[:,None])/heat)
                return h+heat*np.log(s.sum(axis=1)),s/s.sum(axis=1)[:,None]
            a,p=smooth(u);b,q=smooth(l)
            if not derivative:return .5*(a+b),.5*(a-b)
            n=d/r[:,:,None];weights=(p+q)/2
            E=lambda z:np.einsum('bi,bij->bj',z,n)
            A1,A2=E(p),E(q)
            C=(np.eye(2)[None]*np.sum(weights/r,axis=1)[:,None,None]-
               np.einsum('bi,bij,bik->bjk',weights/r,n,n))
            C+=(np.einsum('bi,bij,bik->bjk',weights,n,n)-
                (A1[:,:,None]*A1[:,None,:]+A2[:,:,None]*A2[:,None,:])/2)/heat
            return .5*(a+b),.5*(a-b),(A1+A2)/2,C
        for heat in (12.,2.,.3,.06):
            for it in range(9):
                val,height,grad,C=envelope(v,heat,True)
                step=np.linalg.solve(C+.00002*np.eye(2),grad[:,:,None])[:,:,0]
                # The true objective restricted to this line is strictly
                # convex. Its unique clipped minimum has a continuous scale.
                lo=np.zeros(len(v));hi=np.ones(len(v))
                for _ in range(13):
                    h=(lo+hi)/2;d=(v-h[:,None]*step)[:,None,:]-Z
                    dist=np.sqrt((d*d).sum(axis=2)+delta**2)
                    projection=(d*step[:,None,:]).sum(axis=2)/dist
                    plus=dist+T;minus=dist-T
                    plus=np.exp((plus-plus.max(axis=1)[:,None])/heat)
                    minus=np.exp((minus-minus.max(axis=1)[:,None])/heat)
                    gradline=(projection*plus).sum(axis=1)/plus.sum(axis=1)+(projection*minus).sum(axis=1)/minus.sum(axis=1)
                    lo=np.where(gradline>0,h,lo);hi=np.where(gradline<=0,h,hi)
                v-=((lo+hi)/2)[:,None]*step
        val,height=envelope(v,.06,False)
        out[:,k:k+len(v)]=np.c_[height,v].T
    t,d,a=out.reshape(3,*e.shape)*1e-6
    h0=e*(1+t+d);h1=b*h0+np.sqrt(e*w)*a;h2=w*(1+t-d)+2*b*h1-b*b*h0
    h0,h1,h2=force_symmetry(np.array([h0,h1,h2]))
    det=h0*h2-h1*h1
    return h0,h1,h2,det,[h2/det,-h1/det,h0/det],ref[5],ref[6],ref[7]*np.sqrt(det/ref[3])


def spectral_direction(Y,H,D,ops,tax,band,drop):
    ee,ff,gg=H[:3];g=ff/ee;v=np.sqrt(ee);w=np.sqrt(gg-ff*g)
    P=Y[1]/v;Q=(Y[2]-g*Y[1])/w
    a=dot(P,P)-1;b=dot(P,Q);c=dot(Q,Q)-1
    t=(a+c)/2;d=np.hypot((a-c)/2,b);cost=abs(t)+d
    hi=float(cost.max());limit=max(15e-6,hi-drop*1e-6)
    ii,jj=np.indices(cost.shape)
    ind=np.flatnonzero((((ii%2==0)&(jj%2==0))|(cost>hi-14e-6)).ravel())
    ix=lambda x:np.asarray(x).ravel()[ind]
    theta=np.arctan2(2*b,a-c)/2
    ca=ix(np.cos(theta));sa=ix(np.sin(theta));area=ix(H[7]);area/=max(float(np.mean(area)),1e-14)
    # Include every peak independently of the area quadrature near the pole.
    area=np.clip(area,.30,4.)
    blocks=[];rhs=[];A=[];B=[];curved=[]
    true=raw_model(Y,D);rn=np.cross(Y[2],Y[1],axis=0);rn/=np.sqrt(dot(rn,rn))
    k0,k1,k2=[dot(rn,z) for z in Y[3:]];e,f,h=true[:3];u=f/e;z=h-u*f
    kx=k0/e;ky=(k1-u*k0)/np.sqrt(e*z);kz=(k2-2*u*k1+u*u*k0)/z
    tight=1+2.5*np.clip((.29867*(abs(kx+kz)/2+np.hypot((kx-kz)/2,ky))-.974)/.026,0,3)**2
    for j,op in enumerate(ops):
        _,X,S,XX,XS,SS=[k[ind] for k in op]
        A.append(mul(X,1/ix(v)));B.append(mul(S-mul(X,ix(g)),1/ix(w)))
        K=[U-mul(X,ix(C[0]))-mul(S,ix(C[1])) for U,C in zip((XX,XS,SS),true[5])]
        K0=mul(K[0],1/ix(e));K1=mul(K[1]-mul(K[0],ix(u)),1/ix(np.sqrt(e*z)))
        K2=mul(K[2]-mul(K[1],2*ix(u))+mul(K[0],ix(u*u)),1/ix(z))
        curvature=tax*np.sqrt(area)*ix(tight)
        curved.extend([mul(J,curvature) for J in (K0,K1,K2)])
    for C,S,error in ((ca,sa,ix(t+d)),(-sa,ca,ix(t-d))):
        weight=np.sqrt(area*(.012+np.exp(np.maximum(-18.,(abs(error)-hi)/(band*1e-6)))))
        M=sum(mul(mul(A[j],C)+mul(B[j],S),2*(C*ix(P[j])+S*ix(Q[j]))) for j in range(3))
        blocks.append(mul(M,weight))
        rhs.append(-weight*(error-np.clip(error,-limit,limit)))
    J=vstack(blocks,format='csr');K=vstack(curved,format='csr')
    M=(J.T@J+K.T@K).tocsc();g=J.T@np.concatenate(rhs)
    scale=1/np.maximum(np.sqrt(M.diagonal()),1e-14);U=diags(scale,format='csc')
    coeff=scale*splu((U@M@U).tocsc()+diags(np.full(len(scale),1e-8))).solve(scale*g)
    out=np.empty_like(Y)
    for c,sets in enumerate(ops):
        for l,Z in enumerate(sets):out[l,c]=(Z@coeff).reshape(e.shape)
    return out,coeff

def recover(D,legacy,plan,x,ids,path):
    B=basis(D,legacy,False);chosen={}
    last=None
    for j,(_,_,Y,_) in enumerate(corrected(D,B,plan,x,2)):
        if j in ids:chosen[j]=Y.copy()
        last=Y
    ref=chosen[142];old=raw_model(ref,D);e,f,g=old[:3];b=f/e;w=g-f*b
    n=e.size;A=np.lib.format.open_memmap(path,mode='w+',dtype='float32',shape=(286,3,n))
    for j,(_,_,Y,_) in enumerate(corrected(D,B,plan,x,2)):
        G=gram(Y)
        for h,H in enumerate((G,np.array([G[0,:,::-1],-G[1,:,::-1],G[2,:,::-1]]))):
            u=H[0]/e-1;v=(H[1]-b*H[0])/np.sqrt(e*w);q=(H[2]-2*b*H[1]+b*b*H[0])/w-1
            A[2*j+h]=1e6*np.array([(u+q)/2,(u-q)/2,v]).reshape(3,-1)
    A.flush()
    out=center_from_array(old,A);del A
    return chosen,out

def scale_step(Y,d,target,ref,D,choices):
    P=[]
    for h in choices:
        q=shape(Y+h*d,ref,target,D)
        P.append(q['max_ppm']+.012*q['rms_ppm']+2e5*max(0.,q['focus']-.9997))
    P=np.asarray(P);weights=np.exp(-(P-P.min())/.035)
    return float(weights@choices/weights.sum())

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
    m=int(sys.argv[6]);D=Domain(setup,setup.sites,160,4);H=Domain(setup,setup.sites,248,6)
    nodes=[0,12,18,36,44,61,71,86,97,106,115,128,142]
    mids=[(a+b)//2 for a,b in zip(nodes,nodes[1:])];ids=sorted(set(nodes+mids))
    cs,co=recover(D,old,plan,x,ids,'train-center.npy')
    fs,fo=recover(H,old,plan,x,ids,'test-center.npy')
    lay=construct(D,m);lay2=construct(H,m);bd=waist_columns(D,m);bd2=waist_columns(H,m)
    out=[];current={};past=None;archive={}
    for j in nodes:
        Y=cs[j].copy();Z=fs[j].copy()
        for it in range(3):
            ops=augment(Y,D,lay,bd)
            delta,coef=spectral_direction(Y,co,D,ops,.00016 if it<2 else .00009,5.5 if it<2 else 3.5,14 if it<2 else 8)
            del ops
            other=apply_fine(Y,D,Z,H,lay2,bd2,coef)
            if j==142:delta=.5*(delta+swap(delta));other=.5*(other+swap(other))
            alpha=scale_step(Y,delta,co,cs[142],D,[0.,.04,.12,.3,.55,.85,1.2])
            Y+=alpha*delta;Z+=alpha*other;archive['field_%d_%d'%(j,it)]=alpha*coef
        c,f=Y-cs[j],Z-fs[j]
        def report_node(t,d,v,label,alpha):
            x=shape(cs[t]+alpha*d,cs[142],co,D);y=shape(fs[t]+alpha*v,fs[142],fo,H)
            raw=shape(fs[t],fs[142],fo,H)
            z=dict(node=t,kind=label,alpha=alpha,coarse=x,independent=y,raw=raw,
                   marked=float(np.max(abs(v[0,:,0,[0,-1]]))))
            print('NESTED_CAP',json.dumps(z,default=int),flush=True);out.append(z)
        alpha=scale_step(cs[j],c,co,cs[142],D,[0.,.25,.65,1.])
        report_node(j,c,f,'fitted',alpha)
        if past is not None:
            k,cp,fp=past;t=(k+j)//2;u=(t-k)/(j-k)
            dc=(1-u)*cp+u*c;df=(1-u)*fp+u*f
            hh=scale_step(cs[t],dc,co,cs[142],D,[0.,.10,.35,.65,1.])
            report_node(t,dc,df,'middle',hh)
        past=j,c,f
    np.savez_compressed('cap-controls-'+str(m)+'.npz',**archive)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(out,default=int))
if __name__=='__main__':main()
