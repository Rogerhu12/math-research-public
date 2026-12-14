"""Eliminate each pose's true linear normal height, then realize the selected heights by smooth positions."""
from scipy.optimize import linprog
from r940_include_the_nineteen_dominant_cells_and_the_new_held_out_contact_in_a_true_normal_position_update import *


def optimal_height(delta, bending, limits):
    """Minimize |a-by|+|d-vy| over the allowed interval (scalar plus two-vector)."""
    a,d=delta[:,0],delta[:,1:]
    b,v=bending[:,0],bending[:,1:]
    m=np.linalg.norm(v,axis=1)
    m2=np.maximum(m*m,1.e-30)
    center=np.einsum('ij,ij->i',d,v)/m2
    perpendicular=np.linalg.norm(d-center[:,None]*v,axis=1)
    zero=np.divide(a,b,out=center.copy(),where=np.abs(b)>1.e-14)
    width=np.abs(b)*perpendicular/np.maximum(m*np.sqrt(np.maximum(m*m-b*b,0.)),1.e-30)
    y=np.where(m>np.abs(b),np.clip(zero,center-width,center+width),zero)
    y=np.where((m+np.abs(b))<1.e-13,0.,np.clip(y,-limits,limits))
    residual=delta-y[:,None]*bending
    r0,rv=residual[:,0],residual[:,1:]
    radius=np.linalg.norm(rv,axis=1)
    cov=rv/np.maximum(radius[:,None],1.e-30)
    sign=np.sign(r0)
    uncertain=np.abs(r0)<1.e-7
    slope=np.einsum('ij,ij->i',v,cov)
    sign[uncertain]=np.clip(np.divide(-slope,b,out=np.zeros_like(slope),where=np.abs(b)>1.e-14),-1.,1.)[uncertain]
    uncertain=radius<1.e-7
    coeff=np.clip(-b*sign/np.maximum(m,1.e-30),-1.,1.)
    cov[uncertain]=(coeff[:,None]*v/np.maximum(m[:,None],1.e-30))[uncertain]
    return y,np.abs(r0)+radius,np.column_stack((sign,cov))


def local_fit(grams,bending,limits,target):
    """Four-variable LP with an exact separation oracle at every material time."""
    rows=[];right=[];lo=0.
    for it in range(28):
        y,val,grad=optimal_height(grams-target,bending,limits)
        hi=val.max()
        if hi-lo<.008:
            break
        selected=np.argpartition(val,-8)[-8:]
        weights=grad[selected]
        intercept=(weights*grams[selected]).sum(axis=1)-limits[selected]*np.abs((weights*bending[selected]).sum(axis=1))
        rows.extend(np.c_[-weights,-np.ones(len(weights))])
        right.extend(-intercept)
        sol=linprog([0.,0.,0.,1.],A_ub=np.asarray(rows),b_ub=right,
                    bounds=[(-450.,450.)]*3+[(0.,None)],method='highs')
        if not sol.success:
            raise RuntimeError(sol.message)
        target=sol.x[:3];lo=sol.x[3]
    y,value,_=optimal_height(grams-target,bending,limits)
    return target,y,float(value.max()),float(lo)


def coordinates(rr,rs,ss):
    return np.stack(((rr+ss)/2,(rr-ss)/2,rs),axis=-1)


def physical_rows(D,base,ir,ia):
    U=np.moveaxis(base[-1,1],0,-1)[ir,ia]
    V=np.moveaxis(base[-1,2],0,-1)[ir,ia]
    e=np.linalg.norm(U,axis=1);b=(U*V).sum(1)/e;d=np.sqrt((V*V).sum(1)-b*b)
    data=[];shape=[]
    for side,jj in enumerate((ia,len(D.N.phi)-1-ia)):
        # Gather (time,point,Cartesian coordinate) on the native, labelled surface.
        jets=[np.moveaxis(base[:,i],1,-1)[:,ir,jj,:] for i in range(1,6)]
        u,v,uu,uv,vv=jets
        n=np.cross(u,v);n/=np.linalg.norm(n,axis=-1)[...,None]
        rr=(n*uu).sum(-1)/e**2
        rs=((1-2*side)*(n*uv).sum(-1)/e-b*rr)/d
        ss=((n*vv).sum(-1)-2*b*d*rs-b*b*rr)/d**2
        shape.append(2*coordinates(rr,rs,ss))
        u=u/e[None,:,None]
        v=((1-2*side)*v-b[None,:,None]*u)/d[None,:,None]
        data.append(coordinates((u*u).sum(-1)-1.,(u*v).sum(-1),(v*v).sum(-1)-1.)/MU)
    return np.concatenate(data),np.concatenate(shape)


def design_heights(D,base,ir,ia):
    grams,bending=physical_rows(D,base,ir,ia)
    count,n,_=grams.shape
    limits=np.full(count,14.);limits[[count//2-1,-1]]=0.
    values=np.empty((count,n));prices=np.empty((n,4))
    for i in range(n):
        forms,curve=grams[:,i],bending[:,i]
        start=(forms.max(0)+forms.min(0))/2
        center,_,before,base_lo=local_fit(forms,curve,0.*limits,start)
        target,y,after,after_lo=local_fit(forms,curve,limits,center)
        # Give inactive clocks the smallest height reaching the local target budget.
        delta=forms-target
        lower=np.zeros(count);upper=np.ones(count)
        for j in range(16):
            middle=(lower+upper)/2
            r=delta-(middle*y)[:,None]*curve
            inside=np.abs(r[:,0])+np.linalg.norm(r[:,1:],axis=1)<=after+.08
            upper=np.where(inside,middle,upper);lower=np.where(inside,lower,middle)
        active=np.clip((before-59.)/12.,0.,1.)
        values[:,i]=active*y*upper
        prices[i]=(base_lo,before,after_lo,after)
    angles=np.r_[D.N.phi[ia],D.N.phi[-1-ia]]
    radius=np.tile(D.N.v[ir],2)
    heights=np.concatenate((values[:count//2],values[count//2:]),axis=1)
    print('NORMAL_HEIGHT_ENVELOPE',len(ir),'initial',prices[:,:2].max(0),
          'with_heights',prices[:,2:].max(0),'worst',np.argmax(prices[:,3]),flush=True)
    return radius,angles,heights,np.tile(prices[:,1],2),prices


def smooth_heights(setup,fields):
    radius=np.concatenate([f[0] for f in fields]);angles=np.concatenate([f[1] for f in fields])
    height=np.concatenate([f[2] for f in fields],axis=1)
    price=np.concatenate([f[3] for f in fields])
    # A periodic cosine expansion gives the two meridian mirrors. The first two
    # equal spline coefficients give the waist an even two-jet in the normal height.
    sites=np.asarray(setup.sites)
    breaks=np.unique(np.r_[0.,sites[3:-1:4][sites[3:-1:4]<.93],1.])
    b=np.r_[[0.]*3,breaks,[1.]*3]
    basis=BSpline(b,np.eye(len(b)-4),3,extrapolate=False)
    S=np.eye(len(b)-4)[:,1:];S[0,0]=1.
    modes=2*np.arange(20)
    r=basis(radius)@S
    chi=cutoff(radius)[0]
    trig=np.cos(np.outer(angles,modes))
    A=(r[:,:,None]*trig[:,None,:]*chi[:,None,None]).reshape(len(radius),-1)
    w=.2+np.clip((price-65.)/8,0.,1.)
    A*=w[:,None]
    # Spatial Tikhonov terms remove all unsampled directions and temper focal cost.
    n=S.shape[1];q=len(modes)
    diff=np.diff(np.eye(n),n=2,axis=0)
    smooth=np.kron(diff.T@diff,np.eye(q))
    ridge=np.tile(.12+.35*(modes/modes[-1])**4,n)
    coefficients=np.linalg.solve(A.T@A+.28*smooth+np.diag(ridge**2),A.T@(w[:,None]*height.T)).T
    coefficients=coefficients.reshape(-1,n,q)*MU
    coefficients[-1]=0.
    pol=np.zeros((len(height),1,4,len(breaks)-1,q))
    for i in range(4):
        R=basis(breaks[:-1],nu=i)@S/math.factorial(i)
        pol[:,0,3-i]=np.einsum('ri,tim->trm',R,coefficients)
    return breaks,pol


class QuarterSequence:
    def __init__(self,base):
        self.base=base
    def __getitem__(self,indices):
        assert indices==slice(None,None,4)
        return self.base


def main():

    cfg,af = [json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup = Files(cfg,af); plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1])); x[::2]=raw; x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    records=None
    if Path('belt-quartic.npz').is_file():
        from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
        x=np.load('belt-quartic.npz',allow_pickle=False)['x']
        assert x.shape==(285,5649)
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
        records=restore()
        assert len(records)==11 and sum(map(len,records.values()))==68
    D,base=archive(setup,old,plan,x,128,3,6,'height-fits.npy',records,4)
    normals=NormalAtlas(D,QuarterSequence(base))
    ii,jj,_,_,_=working_sites(D,base)
    sites=set(zip(ii,jj))
    sites.update((i,j) for i in range(0,len(D.N.v),10) for j in range(0,len(D.N.phi)//2+1,3))
    ii,jj=np.array(sorted(sites)).T
    fields=[design_heights(D,base,ii,jj)]
    del base
    Path('height-fits.npy').unlink()
    target,i,j,extra=extended_grid(setup)
    base=stored(target,old,plan,x,records,4,6,'height-training-sharp.npy')
    ii,jj,_,_,_=working_sites(target,base)
    sites=set(zip(ii,jj))|set(extra)
    ii,jj=np.array(sorted(sites)).T
    fields.append(design_heights(target,base,ii,jj))
    del base
    Path('height-training-sharp.npy').unlink()
    knots,pol=smooth_heights(setup,fields)
    np.savez_compressed('height-envelope-field.npz',knots=knots,coefficients=pol[:,0],
                        normal_knots=normals.knots,normal_coefficients=normals.coeff,
                        uniform_price=fields[0][-1],extra_price=fields[1][-1])
    target,i,j,_=extended_grid(setup,True)
    base=stored(target,old,plan,x,records,4,6,'height-retest-sharp.npy')
    result=dict(pair=sharp_pair(target,base,knots,pol,i,j,field=normals.change))
    for a in (0.,.03,.12,.4):
        result['near_'+str(a)]=entire(setup,old,plan,x,target,base,knots,pol,a,records,field=normals.change)
    del base
    Path('height-retest-sharp.npy').unlink()
    D,base=archive(setup,old,plan,x,170,4,6,'height-held.npy',records,4)
    for a in (0.,.03,.12,.4):
        result['held_'+str(a)]=entire(setup,old,plan,x,D,base,knots,pol,a,records,field=normals.change)
    Path('height-envelope-result.json').write_text(json.dumps(result,default=float))


if __name__=='__main__':
    main()
