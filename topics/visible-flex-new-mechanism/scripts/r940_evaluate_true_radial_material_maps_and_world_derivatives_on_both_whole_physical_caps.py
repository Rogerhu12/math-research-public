"""Retest genuine radial material diffeomorphisms of the whole physical 40-span sphere."""
from r940_move_the_entire_thick_sphere_by_three_coupled_cubic_world_coordinate_maps import *
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_trapezoid
from scipy.fft import dct


def cutoff(v):
    z=np.clip((v-.74)/.18,0.,1.)
    return (1.-z**3*(10.-15.*z+6.*z*z),
            -30.*z*z*(1.-z)**2/.18)


def cumulative(source,v,stop):
    speed=np.sqrt(np.sum(np.asarray(source[1])**2,axis=0))
    return cumulative_trapezoid(speed[:stop+1],v[:stop+1],axis=0,initial=0.)


def material_clocks(D,base):
    v=D.N.v;knots=np.r_[v[::6],1.];ng=len(D.N.phi)-1
    stop=int(np.searchsorted(v,.935,side='right')-1)
    ref=cumulative(base[142],v,stop)
    assert len(knots)==103 and np.min(np.diff(ref,axis=0))>0
    result=[];bounds=[]
    for j in range(143):
        length=cumulative(base[j],v,stop)
        displacement=np.zeros((len(knots),ng+1))
        inside=knots<v[stop]
        for angle in range(ng+1):
            target=np.interp(knots[inside],v[:stop+1],ref[:,angle])*(length[-1,angle]/ref[-1,angle])
            displacement[inside,angle]=np.interp(target,length[:,angle],v[:stop+1])-knots[inside]
        spec=dct(displacement,axis=1,type=1)/ng
        spec[:,0]/=2.;spec[:,-1]/=2.
        spec=spec[:,:min(41,ng)]
        if j==142:spec[:]=0.
        spline=CubicSpline(knots,spec,axis=0,bc_type='natural')
        # For the cubic with power coefficients a,b,c,d, enclose its derivative
        # by all three quadratic Bernstein controls on the radial knot interval.
        a,b,c,d=spline.c;h=np.diff(knots)[:,None]
        derivatives=np.array((c,c+b*h,c+2*b*h+3*a*h*h))
        values=np.array((d,d+c*h/3,d+2*c*h/3+b*h*h/3,d+h*(c+h*(b+a*h))))
        bound=np.max(np.sum(abs(derivatives),axis=-1))+11.*np.max(np.sum(abs(values),axis=-1))+1.e-9
        factor=1./max(1.,20.*bound)
        result.append(spline.c*factor);bounds.append((bound,factor))
    return knots,np.array(result),np.array(bounds)


def evaluate_material(knots,poly,v,phi):
    k=np.clip(np.searchsorted(knots,v,side='right')-1,0,len(knots)-2)
    dv=(v-knots[k])[:,None]
    a,b,c,d=poly[:,k]
    val=d+dv*(c+dv*(b+dv*a));der=c+dv*(2*b+3*dv*a)
    modes=2*np.arange(val.shape[1])
    angles=modes[:,None]*phi[None,:]
    cs=np.cos(angles);ds=-modes[:,None]*np.sin(angles)
    chi,dchi=cutoff(v)
    return ((val@cs)*chi[:,None],(der@cs)*chi[:,None]+(val@cs)*dchi[:,None],
            (val@ds)*chi[:,None])


def transformed(D,Y,knots,material,take,scale,coeff):
    vr=D.N.v[take];phi=D.N.phi
    w,wv,wa=material
    r=vr[:,None]+scale*w
    assert np.min(1+scale*wv)>.94 and r.min()>=-1.e-12 and r.max()<1
    k=np.clip(np.searchsorted(knots,r,side='right')-1,0,len(knots)-2)
    h=knots[k+1]-knots[k];off=6*(r-knots[k])/h
    js=np.arange(len(phi))[None,:]
    shape=(*r.shape,3)
    P=np.zeros(shape);U=P.copy();V=P.copy()
    for i in range(6):
        weight=np.ones_like(r)
        for b in range(6):
            if b!=i:weight*=(off-b)/(i-b)
        mr=6*k+i;weight=weight[...,None]
        # Index grid (r,angle) first. The three Cartesian entries are last.
        for dest,source in ((P,0),(U,1),(V,2)):
            col=np.moveaxis(Y[source],0,-1)[mr,js]
            if source==2:col=col*(1-D.N.v[mr])[...,None]
            dest+=weight*col
    V=(V+U*(scale*D.N.L/D.N.C*wa)[...,None])/(1.-vr)[:,None,None]
    U=U*(1.+scale*wv)[...,None]
    if np.any(coeff):
        U+=MU*apply_derivative(P,U,coeff);V+=MU*apply_derivative(P,V,coeff)
    return U,V


def whitened(u,v,e,b,delta,side,n):
    if side:
        u=u[:,::-1];v=-v[:,::-1]
    u=u[:,:n]/e[...,None]
    v=(v[:,:n]-b[...,None]*u)/delta[...,None]
    E=np.sum(u*u,axis=-1);F=np.sum(u*v,axis=-1);G=np.sum(v*v,axis=-1)
    return np.stack(((.5*(E+G)-1.)/MU,.5*(E-G)/MU,F/MU))


def scan(D,base,knots,splines,co,scales,tag):
    take=np.arange(0,len(D.N.v),2)
    mid=base[142];u=np.moveaxis(mid[1][:,take,:],0,-1)
    v=np.moveaxis(mid[2][:,take,:],0,-1);n=(len(D.N.phi)+1)//2
    u=u[:,:n];v=v[:,:n]
    e=np.sqrt(np.sum(u*u,axis=-1));b=np.sum(u*v,axis=-1)/e
    delta=np.sqrt(np.sum(v*v,axis=-1)-b*b)
    path=tag+'-corrected-jets.npy'
    G=np.lib.format.open_memmap(path,mode='w+',dtype='float64',shape=(len(scales),286,3,len(take),n))
    for step,Y in enumerate(base):
        m=evaluate_material(knots,splines[step],D.N.v[take],D.N.phi)
        for k,scale in enumerate(scales):
            U,V=transformed(D,Y,knots,m,take,scale,co[2*step].reshape(3,4))
            if step in (0,142) and scale==0. and not np.any(co[2*step]):
                assert np.max(abs(U-np.moveaxis(Y[1][:,take,:],0,-1)))<2.e-10
                assert np.max(abs(V-np.moveaxis(Y[2][:,take,:],0,-1)))<2.e-10
            for side in (0,1):G[k,2*step+side]=whitened(U,V,e,b,delta,side,n)
    G.flush();angles,W=stress_matrix(16);results={}
    for i,amplitude in enumerate(scales):
        price=all_tangent_price(G[i],angles,W,.004)
        results[str(amplitude)]=price
        print('TRUE_REGISTERED_HALF_KNOTS',tag,amplitude,json.dumps(price),flush=True)
    del G;Path(path).unlink()
    return results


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
    co=np.zeros((285,12))
    if Path('world-cubic-start.npz').is_file():
        co=np.load('world-cubic-start.npz',allow_pickle=False)['b']
    assert co.shape==(285,12) and np.max(coefficient_budget()@abs(co).ravel())<70.00001
    a,base=recover_positions(setup,old,plan,x,120,6,'material-source.npy')
    knots,splines,limits=material_clocks(a,base)
    sig=hashlib.sha256(splines.astype('<f8').tobytes()).hexdigest()
    print('TRUE_RADIAL_MAPS',sig,float(limits[:,0].max()),float(limits[:,1].min()),flush=True)
    scales=[0.,.04,.12,.3,.65,1.]
    data={'train':scan(a,base,knots,splines,co,scales,'train')}
    order=sorted(scales,key=lambda t:data['train'][str(t)]['minimax_ppm'][1])
    selected=next(t for t in order if t>0)
    del a,base;Path('material-source.npy').unlink()
    a,base=recover_positions(setup,old,plan,x,158,6,'material-unseen.npy')
    data['held']=scan(a,base,knots,splines,co,sorted(set((0.,selected,.12,1.))),'held')
    data.update(selected=selected,spline_sha=sig,derivative_bound=limits[:,0].max())
    np.savez_compressed('material-map.npz',knots=knots,splines=splines)
    Path('physical-material-result.json').write_text(json.dumps(data,default=float))
if __name__=='__main__':main()
