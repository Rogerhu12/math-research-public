"""Cover every time on spatial grids after the true material map crosses radial knots."""
from r940_evaluate_true_radial_material_maps_and_world_derivatives_on_both_whole_physical_caps import *


def bern(degree,t):
    return np.stack([comb(degree,i)*t**i*(1-t)**(degree-i) for i in range(degree+1)],axis=-1)


def lag(nodes,t):
    vals=[]
    for i,base in enumerate(nodes):
        v=np.ones_like(t)
        for j,other in enumerate(nodes):
            if j!=i:v*=(t-other)/(base-other)
        vals.append(v)
    return np.stack(vals,axis=-1)


def elevate(first,last):
    return np.array([[comb(first,i)*comb(last-first,k-i)/comb(last,k)
                      if 0<=k-i<=last-first else 0. for i in range(first+1)] for k in range(last+1)])


def product(u,v,a,b):
    # Terms uu' and vv' give the two diagonal entries. Each ordered pair
    # also contributes half the two mixed entries, including unequal degrees.
    du=len(u)-1;dv=len(a)-1;out=np.zeros((du+dv+1,*u.shape[1:-1],3))
    for i in range(du+1):
        for j in range(dv+1):
            k=i+j;w=comb(du,i)*comb(dv,j)/comb(du+dv,k)
            x=np.sum(u[i]*a[j],axis=-1);z=np.sum(v[i]*b[j],axis=-1)
            y=.5*np.sum(u[i]*b[j]+v[i]*a[j],axis=-1)
            out[k,:,:,0]+=.5*w*(x+z);out[k,:,:,1]+=.5*w*(x-z);out[k,:,:,2]+=w*y
    return out


def jac(pos,vec,c):
    diagonal=c[...,0]+np.einsum('...j,...ij->...i',pos*pos/4,c[...,1:])
    return diagonal*vec+(pos/2)*np.einsum('...j,...ij->...i',pos*vec,c[...,1:])


def section(source,grid,mat0,mat1,lower,upper,side,cvec,check,degree):
    knots,vr,cols,e,b,delta,lc=grid
    ncol=len(cols)
    midpoint=(lower+upper)/2
    maps=lambda t:[z+(w-z)*t for z,w in zip(mat0,mat1)]
    k=np.clip(np.searchsorted(knots,vr[:,None]+maps(midpoint)[0],side='right')-1,0,len(knots)-2)
    h=knots[k+1]-knots[k]
    table=np.stack([source[6*k+q,cols[None,:]] for q in range(6)],axis=3)
    def read(value):
        t=lower+(upper-lower)*value
        w,wv,wa=maps(t)
        phase=(vr[:,None]+w-knots[k])/h
        assert phase.min()>-2.e-8 and phase.max()<1.+2.e-8
        ts=lag(np.arange(4)/3,t);rs=lag(np.arange(6)/6,phase)
        jets=np.einsum('...t,...r,...trfc->...fc',ts,rs,table,optimize=True)
        p,u0,v0=[jets[...,j,:] for j in range(3)]
        uu=u0*(1+wv)[...,None]
        vv=(v0+u0*(lc*wa)[...,None])/(1.-vr)[:,None,None]
        if side:vv=-vv
        u=uu/e[...,None];v=(vv-b[...,None]*u)/delta[...,None]
        return p,u,v
    nodes=(1-np.cos(np.arange(9)*np.pi/8))/2
    vals=np.asarray([read(t) for t in nodes])
    inv=np.linalg.inv(bern(8,nodes))
    pos,u,v=np.einsum('ab,bfxyc->faxyc',inv,vals)
    out=product(u,v,u,v)
    out[:,:,:,0]-=1.
    out/=MU
    if degree>16:
        out=np.einsum('ij,jxyc->ixyc',elevate(16,degree),out)
    if np.any(cvec):
        assert degree==34
        ts=(1-np.cos(np.arange(27)*np.pi/26))/2
        q=bern(8,ts);lift=[]
        for x,ba in zip(ts,q):
            pi,ui,vi=[np.einsum('i,ixyc->xyc',ba,z) for z in (pos,u,v)]
            time=lower+(upper-lower)*x
            c=np.einsum('...j,ja->...a',bern(2,time),cvec).reshape((*time.shape,3,4))
            lift.append([jac(pi,ui,c),jac(pi,vi,c)])
        lu,lv=np.einsum('ab,bfxyc->faxyc',np.linalg.inv(bern(26,ts)),np.asarray(lift))
        out+=2*product(u,v,lu,lv)
    if check:
        x=.371837;pt,ut,vt=read(x)
        phase=lower+x*(upper-lower)
        c=np.einsum('...j,ja->...a',bern(2,phase),cvec).reshape((*phase.shape,3,4))
        lu=jac(pt,ut,c);lv=jac(pt,vt,c)
        uq=ut+MU*lu;vq=vt+MU*lv
        sq=lambda m,n:np.sum(m*n,axis=-1)
        a=(sq(uq,uq)-1)/MU-MU*sq(lu,lu)
        d=(sq(vq,vq)-1)/MU-MU*sq(lv,lv)
        f=sq(uq,vq)/MU-MU*sq(lu,lv)
        raw=np.stack(((a+d)/2,(a-d)/2,f),axis=-1)
        error=float(np.max(abs(np.einsum('a,axyc->xyc',bern(degree,x),out)-raw)))
        assert error<.00015,(error,side)
    return out.transpose(0,3,1,2)


def cuts(knots,r0,r1):
    m=len(knots)-1
    i0=np.clip(np.searchsorted(knots,r0,side='right')-1,0,m-1)
    i1=np.clip(np.searchsorted(knots,r1,side='right')-1,0,m-1)
    difference=i1-i0;span=int(np.max(abs(difference)))
    assert span<=1,'selected radial-grid point crosses more than one source knot'
    zeros=np.zeros_like(r0);ones=np.ones_like(r0)
    k=np.where(difference>0,i0+1,i0)
    value=np.divide(knots[k]-r0,r1-r0,out=ones.copy(),where=difference!=0)
    return (zeros,np.clip(value,0.,1.),ones)


def full_price(bank):
    angles,W=stress_matrix(16)
    raw=bank.reshape(-1,3,*bank.shape[-2:])
    unused,unused,A,unused,upper=cover(raw,angles,W)
    lower=all_tangent_price(np.asarray(bank[:,0]),angles,W,.004)
    cost=lower['minimax_ppm'][0];best=cost/(1.-MU*cost)
    pos=np.ravel_multi_index(tuple(lower['point']),bank.shape[-2:]);count=0
    arr=bank.reshape(len(bank),bank.shape[1],3,-1)
    for j in np.argsort(-upper):
        if upper[j]<best+.0001:break
        lo,hi,record=at_point(arr[:,:,:,j],angles,A,.004)
        upper[j]=min(upper[j],hi+3.e-5);count+=1
        if lo>best:best=lo;pos=int(j)
    conv=lambda x:float(x/(1+MU*x))
    return dict(proxy_grid_ppm=[conv(best),conv(max(best,float(upper.max())))],
                point=list(map(int,np.unravel_index(pos,bank.shape[-2:]))),solved_sites=count)


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40);m=int(sys.argv[6])
    ar=np.load('material-map.npz',allow_pickle=False)
    knots=ar['knots'];splines=ar['splines']
    info=json.loads(Path('physical-material-result.json').read_text())
    amp=float(sys.argv[7]) if len(sys.argv)>7 else float(info['selected'])
    sig=hashlib.sha256(splines.astype('<f8').tobytes()).hexdigest()
    assert sig==info['spline_sha'] and 0<=amp<=1
    co=np.zeros((285,12))
    if Path('world-cubic-start.npz').is_file():co=np.load('world-cubic-start.npz',allow_pickle=False)['b']
    degree=34 if np.any(co) else 16
    az=m;rad=2 if m<120 else 3
    D=Domain(setup,setup.sites,az,6);V=basis(D,old,False)
    take=np.arange(0,len(D.N.v),6//rad);vr=D.N.v[take]
    n=az//2+1;indices=[np.arange(n),az-np.arange(n)]
    for _,_,mid,_ in corrected(D,V,plan,x,2):pass
    u0,v0=[np.moveaxis(mid[j][:,take,:n],0,-1) for j in (1,2)]
    e=np.sqrt(np.sum(u0*u0,axis=-1));b=np.sum(u0*v0,axis=-1)/e
    delta=np.sqrt(np.sum(v0*v0,axis=-1)-b*b)
    spatial=[(knots,vr,cols,e,b,delta,D.N.L/D.N.C) for cols in indices]
    mats=[tuple(amp*a for a in evaluate_material(knots,pol,vr,D.N.phi)) for pol in splines]
    bank=np.lib.format.open_memmap('true-gauge-spacetime.npy',mode='w+',dtype='float32',
                                 shape=(568,degree+1,3,len(vr),n))
    samples=[];half=0;nonempty=0
    for _,_,Y,_ in corrected(D,V,plan,x,6):
        arr=np.moveaxis(Y[:3],1,-1).copy()
        arr[2]*=(1-D.N.v)[:,None,None]
        samples.append(arr)
        if len(samples)<4:continue
        source=np.asarray(samples).transpose(2,3,0,1,4)
        for side,cols in enumerate(indices):
            m0=[a[:,cols] for a in mats[half]];m1=[a[:,cols] for a in mats[half+1]]
            ts=cuts(knots,vr[:,None]+m0[0],vr[:,None]+m1[0])
            nonempty+=int(np.sum((ts[1]>0)&(ts[1]<1)))
            for i in (0,1):
                bank[(2*half+side)*2+i]=section(source,spatial[side],m0,m1,ts[i],ts[i+1],side,
                                                  co[2*half:2*half+3],half%31==0,degree)
        samples=samples[-1:];half+=1
    assert half==142
    bank.flush();r=full_price(bank)
    # For the cubic world map the difference from the true free-target price
    # is uniformly <.002451 ppm; with zero world perturbation the bank is exact in time.
    r.update(amplitude=amp,az=az,rad=rad,degree=degree,spatial_knot_crossings=nonempty,
             physical_price_allowance_ppm=.002451 if degree==34 else 0.)
    print('REGISTERED_WHOLE_CLOCK',json.dumps(r),flush=True)
    Path('whole-clock-material.json').write_text(json.dumps(r))
if __name__=='__main__':main()
