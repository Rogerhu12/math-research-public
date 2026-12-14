"""Choose one comparison on all 143 physical half-knots and their exchanged images.

The two parity components of a real position field act on both temporal
halves. Positions at an unfitted half-knot always include their original
full calibrated physical position. All reported eigenvalues use its three
actual Gram entries. Spatial and temporal enclosures remain separate.
"""
from r940_retest_the_same_whole_disk_fields_in_space_and_between_the_real_143_half_link_positions import *
from r940_solve_the_discrete_exchange_on_whole_initial_and_intermediate_physical_spheres_by_alternating_linear_equations import project_fields


def realize_layers(base,j,layers):
    y=base[j].copy()
    for knots,changes,amplitude in layers:
        y+=amplitude*interpolate(j,knots,changes)
    return y


def interpolate(j,knots,changes):
    k=np.searchsorted(knots,j)
    if k<len(knots) and j==knots[k]:return changes[k]
    left,right=knots[k-1:k+1];v=(j-left)/(right-left)
    return (1-v)*changes[k-1]+v*changes[k]


def price_rows(rows,hi,lo):
    # Each row is (1,cos(2t),sin(2t)). Optimize the upper and lower
    # directional errors of all positions after taking time extrema.
    bias=np.concatenate([hi,-lo],axis=0);a=np.vstack([-rows,rows])
    flat=bias.reshape(len(a),-1);out=np.empty((3,flat.shape[1]))
    pinv=np.linalg.pinv(rows)
    for first in range(0,flat.shape[1],960):
        b=flat[:,first:first+960].T
        x=((b[:,:len(rows)]-b[:,len(rows):])/2)@pinv.T
        for heat in (2.5,.65,.16,.055):
            for step in range(7):
                val=x@a.T+b;ex=np.exp((val-val.max(axis=1)[:,None])/heat)
                weight=ex/ex.sum(axis=1)[:,None];grad=weight@a
                Hess=(np.einsum('bi,ij,ik->bjk',weight,a,a)-grad[:,:,None]*grad[:,None,:])/heat
                dx=np.linalg.solve(Hess+1e-4*np.eye(3),grad[:,:,None])[:,:,0]
                slope=dx@a.T;left=np.zeros(len(x));right=np.ones(len(x))
                for i in range(10):
                    mid=(left+right)/2;v=val-mid[:,None]*slope
                    d=(np.exp((v-v.max(axis=1)[:,None])/heat)*slope).sum(axis=1)
                    left=np.where(d>0,mid,left);right=np.where(d<=0,mid,right)
                x-=(.5*(left+right))[:,None]*dx
        out[:,first:first+len(b)]=x.T
    return out.reshape(3,*hi.shape[1:])


def actual_center(base,layers,ref,dirs):
    e,f,g=ref[:3];b=f/e;w=g-b*f
    theta=2*np.pi*np.arange(dirs)/dirs
    a=np.stack([np.ones(dirs),np.cos(theta),np.sin(theta)],axis=1)
    upper=np.full((dirs,*e.shape),-np.inf);lower=np.full_like(upper,np.inf)
    for j in range(143):
        Y=realize_layers(base,j,layers);G=gram(Y)
        for P in (G,(G[0,:,::-1],-G[1,:,::-1],G[2,:,::-1])):
            u=P[0]/e-1;v=(P[1]-b*P[0])/np.sqrt(e*w);z=(P[2]-2*b*P[1]+b*b*P[0])/w-1
            vals=(.5*(u+z)[None]+.5*(u-z)[None]*a[:,1,None,None]+v[None]*a[:,2,None,None])*1.e6
            np.maximum(upper,vals,out=upper);np.minimum(lower,vals,out=lower)
    t,d,c=price_rows(a,upper,lower)*1.e-6
    h=e*(1+t+d);p=b*h+c*np.sqrt(e*w);q=w*(1+t-d)+2*b*p-b*b*h
    h,p,q=force_symmetry(np.asarray([h,p,q]));det=h*q-p*p
    return h,p,q,det,[q/det,-p/det,h/det],ref[5],ref[6],ref[7]*np.sqrt(det/ref[3])


def rate(p):
    return p['max_ppm']+.025*p['rms_ppm']+3e5*max(0.,p['focus']-.99965)


def scan(base,layers,ref,target,D):
    ans=[shape(realize_layers(base,j,layers),ref,target,D) for j in range(143)]
    prices=np.asarray([rate(p) for p in ans]);peak=np.asarray([p['max_ppm'] for p in ans])
    # The soft maximum is an optimization score; the true sampled maximum is separately logged.
    objective=1.4*np.log(np.exp((prices-prices.max())/1.4).mean())+prices.max()
    return ans,objective,dict(peak=float(peak.max()),pose=int(peak.argmax()),
              worst_focal=max(p['focus'] for p in ans),ordered=np.argsort(-peak)[:9].tolist())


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
    D=Domain(setup,setup.sites,144,4);V=basis(D,old,False);base=None
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if base is None:base=np.lib.format.open_memmap('actual.npy',mode='w+',dtype='float64',shape=(143,*Y.shape))
        base[j]=Y
    assert j==142
    base.flush();del V
    ref=base[142];old=raw_model(ref,D)
    lay=construct(D,m);bd=waist_columns(D,m);layers=[];archive={};results=[]
    for iteration in range(3):
        target=actual_center(base,layers,old,24)
        prices,baseline,begin=scan(base,layers,ref,target,D)
        print('PAIRED_ALL',iteration,json.dumps(begin),flush=True)
        results.append(dict(sweep=iteration,begin=begin,all_prices=prices))
        if iteration==2:break
        bins=[(1,28),(28,58),(58,87),(87,112),(112,142)]
        knots=[0]+[max(range(a,b),key=lambda j:rate(prices[j])) for a,b in bins]+[142]
        changes=[];archive['knots_'+str(iteration)]=knots
        for j in knots:
            Y=realize_layers(base,j,layers);ops=augment(Y,D,lay,bd);moves=[];cs=[]
            for sg in ((1,) if j==142 else (-1,1)):
                pieces=project_fields(ops,Y[0,0].shape,sg)
                dy,coef=spectral_direction(Y,target,D,pieces,.00019 if iteration==0 else .00011,4.,12.)
                moves.append(dy);cs.append(coef)
                del pieces
            del ops
            if len(moves)==1:moves.append(0.0)
            trial=[(a,b) for a in (0.,.25,.65,1.) for b in ((0.,.25,.65,1.) if len(cs)==2 else (0.,))]
            costs=np.array([rate(shape(Y+a*moves[0]+b*moves[1],ref,target,D)) for a,b in trial])
            weights=np.exp(-(costs-costs.min())/.10);aa,bb=weights@np.asarray(trial)/weights.sum()
            changes.append(aa*moves[0]+bb*moves[1]);assert abs(changes[-1][0,:,0,[0,-1]]).max()<1.e-11
            for k,coef in enumerate(cs):archive['physical_%d_%d_%d'%(iteration,j,k)]=(aa if k==0 else bb)*coef
            print('PAIRED_NODE',iteration,j,float(aa),float(bb),float(costs.min()),flush=True)
        choices=(0.,.18,.5,.82,1.);obj=[]
        for a in choices:
            _,v,rep=scan(base,layers+[(knots,changes,a)],ref,target,D)
            obj.append(v);results.append(dict(sweep=iteration,step=a,objective=v,report=rep))
        z=np.exp(-(np.array(obj)-min(obj))/.05);alpha=float((z@choices)/z.sum())
        archive['multiplier_'+str(iteration)]=alpha;layers.append((knots,changes,alpha))
        print('PAIRED_STEP',iteration,knots,obj,alpha,flush=True)
    np.savez_compressed('cap-controls-'+str(m)+'.npz',**archive)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(results,default=int))
if __name__=='__main__':main()
