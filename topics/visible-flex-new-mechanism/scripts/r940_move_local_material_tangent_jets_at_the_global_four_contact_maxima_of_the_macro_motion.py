"""Price actual Cartesian fields with localized first-jet control at global stress contacts."""
from r940_separate_all_material_sites_and_both_extremal_times_before_updating_the_actual_macro_positions import *


def compact_jet(x,center,width,linear):
    u=(x-center)/width
    v=np.maximum(1-u*u,0.)
    f=v**4;first=-8*u*v**3;second=-8*v**3+48*u*u*v*v
    if linear:
        return [width*u*f,f+u*first,(2*first+u*second)/width]
    return [f,first/width,second/(width*width)]


def reflected_jet(x,center,width,linear,lower_sign,upper=None,upper_sign=1):
    out=compact_jet(x,center,width,linear)
    left=compact_jet(-x,center,width,linear)
    for d in range(3):
        out[d]+=lower_sign*(-1)**d*left[d]
    if upper is not None:
        right=compact_jet(2*upper-x,center,width,linear)
        for d in range(3):
            out[d]+=upper_sign*(-1)**d*right[d]
    return out


def stress_regions(cases,angles,weights):
    candidates=[]
    for D,base,unused in cases:
        grid=MaterialGrid(D,base,[],raw_model(base[142],D),angles)
        worst,contacts=grid.scan(np.empty(0),weights)
        for a,p,value,atoms in contacts:
            v=float(D.N.v[a])
            for side in (0,1):
                mass=sum(abs(s) for s,j,ang in atoms if j%2==side)
                if mass<.07:continue
                j=p if side==0 else len(D.N.phi)-1-p
                phi=float(D.N.phi[j])
                if v>.90 or (v<.032 and min(phi,np.pi/2-phi)<.089):continue
                candidates.append((value+.15*mass,v,phi))
    chosen=[]
    for price,v,phi in sorted(candidates,reverse=True):
        if any(((v-r)/.029)**2+((phi-t)/.067)**2<1 for r,t in chosen):continue
        chosen.append((v,phi))
        if len(chosen)==12:break
    if not chosen:raise ValueError('no admissible stress centers')
    print('TRUE_SPATIAL_STRESS_CENTERS',chosen,flush=True)
    return chosen


def localized_fields(D,old,centers):
    v=np.asarray(D.N.v);phi=np.asarray(D.N.phi)
    length=float(np.asarray(D.N.L).ravel()[0])
    width=np.asarray(D.lam).reshape(-1)
    assert len(width)==len(v)
    output=[]
    for c,original in enumerate(old):
        jets=[original];local=[]
        for r,angle in centers:
            rw=.031;aw=.086
            for radial in (True,False):
                R=reflected_jet(v,r,rw,radial,1 if c<2 else -1)
                P=reflected_jet(phi,angle,aw,not radial,-1 if c==1 else 1,np.pi/2,-1 if c==0 else 1)
                unit=length if radial else float(np.interp(r,v,width))
                deriv=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
                jet=np.stack([unit*(R[i]/length**i)[:,None]*(P[j][None,:]/width[:,None]**j) for i,j in deriv])
                # A symmetric derivative at an axis may vanish. Preserve the same
                # column order on every mesh, including a zero column there.
                assert np.abs(jet[0,0,[0,-1]]).max()<1.e-10
                local.append(jet)
        jets.append(np.stack(local))
        output.append(np.concatenate(jets))
    return output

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
    grids=[];retained=[];transforms=None
    angles,W=stress_matrix(m);verify_supports(angles,W)
    for az,rad in ((112,3),(196,5)):
        D,base=recover_positions(setup,old,plan,x,az,rad,'local-prices-'+str(az)+'.npy')
        fields,transforms=make_fields(base,transforms)
        retained.append((D,base,fields))
    centers=stress_regions(retained,angles,W)
    for D,base,oldfields in retained:
        fields=localized_fields(D,oldfields,centers)
        grids.append(MaterialGrid(D,base,fields,raw_model(base[142],D),angles))
    del retained,oldfields,fields
    count=sum(grids[0].counts)
    co=solve_bundle(grids,W,count,2.8,20)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,clocks=CLOCKS,centers=centers)
    report={}
    for grid in grids:
        for scale in (0.,.10,.30,.65,1.):
            moves=corrections(grid.fields,scale*co)
            _,s,_=full_test(grid.base,moves,grid.D,'LOCALIZED_TRUE_'+str(grid.e.shape)+'_'+str(scale))
            report[str(grid.e.shape)+'_'+str(scale)]=s
    del grids,grid,D,base,moves
    D,base=recover_positions(setup,old,plan,x,154,4,'untrained-local-prices.npy')
    secants,_=make_fields(base,transforms)
    fields=localized_fields(D,secants,centers)
    for scale in (0.,.10,.30,.65,1.):
        moves=corrections(fields,scale*co)
        _,s,_=full_test(base,moves,D,'LOCALIZED_INDEPENDENT_'+str(scale))
        report['untrained_'+str(scale)]=s
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(report,default=int))
if __name__=='__main__':main()
