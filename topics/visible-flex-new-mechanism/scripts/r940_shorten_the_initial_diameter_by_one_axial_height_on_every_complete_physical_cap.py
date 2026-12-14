"""Price a single time-independent axial material displacement and its actual initial diameter."""
from r940_fit_three_coordinate_amplitudes_at_every_quarter_of_the_actual_complete_motion import *
from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
from scipy.interpolate import PchipInterpolator


def height_profiles(D,zmin,zmax,peak_v):
    v=D.N.v;L=D.N.L
    # Place the derivative where the whole-clock vertical tangent covectors vary least.
    spread=np.max(zmax-zmin,axis=(0,2))
    results=[]
    end=min(.89,max(.20,float(peak_v)-.012))
    for left,right,power in ((0.,end,0),(.03,end,1),(.005,end,2),(.055,min(.94,end+.09),3)):
        length=right-left
        t=np.clip((v-left)/length,0.,1.)
        weight=t*t*(1.-t)**2
        if power:
            floor=.08*np.max(spread[(v>left)&(v<right)])
            weight/=np.maximum(floor,spread)**power
        # The primitive of a C1 interpolated derivative is C2 over every knot.
        weight[(v<=left)|(v>=right)]=0.
        vp=np.r_[v,1.]
        density=PchipInterpolator(vp,np.r_[weight,0.])
        primitive=density.antiderivative()
        norm=float(primitive(1.)-primitive(0.))
        assert norm>0
        results.append(np.stack(((primitive(v)-primitive(0.))/norm,
                                 density(v)/(norm*L),density(v,1)/(norm*L**2))))
    return results


def trial(D,Y,profile,amplitude):
    X=Y.copy()
    for k,h in zip((0,1,3),profile):
        X[k,2]-=amplitude*h[:,None]
    return X


def main():
    cfg,af=[json.loads(Path(a).read_text()) for a in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for f in sys.argv[3:6]:plan.extend(json.loads(Path(f).read_text()))
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    x=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
    records=restore()
    assert len(records)==11 and sum(map(len,records.values()))==68
    az=int(sys.argv[6]);rad=3 if az<200 else 5
    D=Domain(setup,setup.sites,az,rad);V=basis(D,old,False)
    nt=3
    zmin=None;zmax=None;start=None
    for i,t,Y,_ in position_stream(D,V,plan,x,records,nt):
        dz=Y[[1,2],2]
        if zmin is None:
            zmin=dz.copy();zmax=dz.copy();start=Y.copy()
        else:zmin=np.minimum(zmin,dz);zmax=np.maximum(zmax,dz)
    mid=Y.copy()
    rinit=np.linalg.norm(start[0],axis=0)
    peak=np.unravel_index(int(np.argmax(rinit)),rinit.shape)
    profiles=height_profiles(D,zmin,zmax,D.N.v[peak[0]])
    sign=float(np.sign(np.mean(start[0,2,-1])))
    assert abs(sign)==1.
    # The same profile and amplitude are used on all times of both caps.
    tests=[(0,0.)]+[(k,a) for k in range(len(profiles)) for a in (.0001,.00035,.00075,.0013)]
    n=len(D.N.phi)//2+1
    banks=[];refs=[];radius=[];foc=[]
    for k,(mode,amp) in enumerate(tests):
        Z=trial(D,mid,profiles[mode],sign*amp)
        u,v=[np.moveaxis(Z[j,:,:,:n],0,-1) for j in (1,2)]
        e=np.linalg.norm(u,axis=-1);b=(u*v).sum(-1)/e;d=np.sqrt((v*v).sum(-1)-b*b)
        refs.append((e,b,d))
        Z0=trial(D,start,profiles[mode],sign*amp)
        radius.append(np.linalg.norm(Z0[0],axis=0).max())
        banks.append(np.lib.format.open_memmap('fixed-cap-'+str(k)+'.npy',mode='w+',dtype='float32',
                     shape=(2*(nt*71+1),3,len(e),n)))
        foc.append(0.)
    for i,(_,_,Y,_) in enumerate(position_stream(D,V,plan,x,records,nt)):
        for j,(k,amp) in enumerate(tests):
            Z=trial(D,Y,profiles[k],sign*amp)
            u,v=[np.moveaxis(Z[jj],0,-1) for jj in (1,2)]
            e,b,d=refs[j]
            for side in (0,1):
                banks[j][2*i+side]=whitened(u,v,e,b,d,side,n)
            foc[j]=max(foc[j],float(curvature(Z))*.2*radius[j])
    a,W=stress_matrix(16);out=[]
    for j,(k,amp) in enumerate(tests):
        val=all_tangent_price(banks[j],a,W,.004)
        item=dict(profile=k,amplitude=amp,sampled_initial_diameter=float(2*radius[j]),
            sampled_relative_focus=foc[j],sampled_ppm=val['minimax_ppm'],point=val['point'])
        print('COMMON_HEIGHT_ACROSS_THE_CLOCK',item,flush=True);out.append(item)
    Path('actual-cap-height.json').write_text(json.dumps(out))
if __name__=='__main__':main()
