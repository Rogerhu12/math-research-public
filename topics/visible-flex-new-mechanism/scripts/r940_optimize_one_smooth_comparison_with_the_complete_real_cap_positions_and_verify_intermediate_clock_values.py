"""Joint free comparison and changing, complete calibrated physical caps.

A symmetric strictly convex pointwise system determines the comparison from
finitely many actual physical Gram fields. It is kept on the same material
coordinates when the physical positions are updated and at held-out times.
"""
from r940_fit_the_two_entire_interchanged_caps_to_the_same_physical_middle_metric_with_a_signed_focal_penalty import *


def gram(X):
    return np.array([dot(X[1],X[1]),dot(X[1],X[2]),dot(X[2],X[2])])


def force_symmetry(H):
    Y=H[:,:,::-1].copy();Y[1]*=-1.
    return .5*(H+Y)


def center(original,surfaces):
    A,B,C=original[:3]
    b=B/A;w=C-B*b;cross=np.sqrt(A*w)
    raw=[gram(Y) for Y in surfaces]
    ext=[]
    for V in raw:
        Q=V[:,:,::-1].copy();Q[1]*=-1
        ext.extend([V,Q])
    E=np.array([np.array([g[0]/A-1,
                np.sqrt(2)*(g[1]-b*g[0])/cross,
                (g[2]-2*b*g[1]+b*b*g[0])/w-1])*1.e6 for g in ext])
    v=np.mean(E,axis=0)
    # The p=6 loss uses all tensor entries, with a smooth positive floor.
    for i in range(100):
        w2=(1.+np.sum((E-v)**2,axis=1)/225)**2
        fix=np.sum(w2[:,None,:,:]*E,axis=0)/np.sum(w2,axis=0)
        v+=.175*(fix-v)
    e=v/1e6
    h0=A*(1+e[0]);h1=b*h0+cross*e[1]/np.sqrt(2)
    h2=w*(1+e[2])+2*b*h1-b*b*h0
    h0,h1,h2=force_symmetry(np.array([h0,h1,h2]))
    det=h0*h2-h1*h1
    return (h0,h1,h2,det,[h2/det,-h1/det,h0/det],original[5],original[6],
            original[7]*np.sqrt(det/original[3]))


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
    m=int(sys.argv[6]);lay=layout(D,m)
    physical=[base[j].copy() for j in coarse]
    coeff=[np.zeros(lay[-1]) for j in coarse]
    prices=[]
    for outer in range(3):
        model=center(original,physical)
        for i,(j,Y) in enumerate(zip(coarse,physical)):
            p0=shape(Y,base[142],model,D)
            d,v=corrected_step(Y,model,D,lay,m,.00055,2 if outer else 1)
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
        print('FREE_STAGE',outer,'max',max(p['max_ppm'] for p in tab),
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
        print('FREE_CAP',json.dumps(record,default=int),flush=True)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(dict(
        coarse=coarse.tolist(),modes=m,prices=prices,coefficients=[v.tolist() for v in coeff]),default=int))

if __name__=='__main__':main()
