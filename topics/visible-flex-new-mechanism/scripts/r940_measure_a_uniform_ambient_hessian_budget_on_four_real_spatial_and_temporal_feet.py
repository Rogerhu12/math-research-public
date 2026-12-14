"""Search real spatial and temporal feet for a lower bound under a uniform ambient Hessian cap."""
from r940_exchange_all_spatial_contacts_and_continuous_clock_rows_in_the_convex_physical_coordinate_problem import *


GRADIENT=70.e-6
HESSIAN=np.sqrt(3.)*GRADIENT
DIRECTIONS=8
OFFSETS=((0,1),(0,3),(1,0),(2,0),(3,0),(4,0),(1,1),(2,3),(2,-3),(4,5),(4,-5))
DENOM=4*(1+79.e-6)/(1-79.e-6)*(1+GRADIENT)**2


def slices(n,increment):
    if increment>=0:return slice(0,n-increment),slice(increment,n)
    return slice(-increment,n),slice(0,n+increment)


def squared(v):
    return np.einsum('...c,...c->...',v,v)


def compare(P,T,dr,da):
    r,r2=slices(T.shape[1],dr);a,a2=slices(T.shape[2],da)
    u=T[:,r,a];v=T[:,r2,a2]
    ru=squared(u);rv=squared(v)
    d=np.sqrt(squared(P[r,a]-P[r2,a2]))
    nuclear=np.sqrt((ru-rv)**2+4*squared(np.cross(u,v)))
    bound=((2*GRADIENT+GRADIENT**2)*nuclear+
           2*(1+GRADIENT)*HESSIAN*d[None]*np.minimum(ru,rv))
    return (ru-rv-bound)/MU,(ru-rv+bound)/MU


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
    az,rad=120,2
    D=Domain(setup,setup.sites,az,rad)
    sources=basis(D,old,False)
    theta=np.arange(DIRECTIONS)*np.pi/DIRECTIONS
    ca=np.cos(theta)[:,None,None,None];sa=np.sin(theta)[:,None,None,None]
    states={};clocks=[]
    for step,(link,frac,Y,unused) in enumerate(corrected(D,sources,plan,x,1)):
        for side in (0,1):
            X=Y[:3] if side==0 else Y[:3,:,: ,::-1]
            P,Tu,Tv=np.moveaxis(X,1,-1)
            ray=ca*Tu[None]+(1-2*side)*sa*Tv[None]
            if step==side==0:
                norm=np.sqrt(squared(ray))
                assert norm.min()>.001 and np.isfinite(norm).all()
            ray=ray/norm[...,None]
            assert np.max(abs(squared(ray)-1.))<.000165
            clocks.append((int(link),float(frac),side))
            tm=len(clocks)-1
            for off in OFFSETS:
                lo,hi=compare(P,ray,*off)
                if off not in states:
                    states[off]=(lo,hi,np.full(lo.shape,tm,dtype='int16'),np.full(hi.shape,tm,dtype='int16'))
                else:
                    best,worst,up,dn=states[off]
                    up[lo>best]=tm;dn[hi<worst]=tm
                    np.maximum(best,lo,out=best);np.minimum(worst,hi,out=worst)
    candidates=[]
    for off,(lo,hi,tp,tm) in states.items():
        reduced=(lo-hi)/DENOM
        dr,da=off
        chosen=np.unravel_index(reduced.argmax(),reduced.shape)
        ia,ir,ip=map(int,chosen)
        vr=ir+max(-dr,0);vp=ip+max(-da,0)
        sites=[(vr,vp),(vr+dr,vp+da)]
        candidates.append(dict(ppm=float(reduced[chosen]),ray=ia,directions=DIRECTIONS,
            sites=sites,material=[(float(D.N.v[a]),float(D.N.phi[b])) for a,b in sites],
            high=clocks[tp[chosen]],low=clocks[tm[chosen]],
            high_adjusted=float(lo[chosen]),low_adjusted=float(hi[chosen]),az=az,rad=rad))
    candidates.sort(key=lambda x:-x['ppm'])
    Path('world-hessian-witness.json').write_text(json.dumps(candidates,sort_keys=True,separators=(',',':')))
    print('SPATIAL_TEMPORAL_SLOPE_FLOOR',json.dumps(candidates[:3]),flush=True)
if __name__=='__main__':main()
