"""Insert the measured signed cap-pressure moments on the opposite physical height."""
import json
import sys
from pathlib import Path

import numpy as np

import r634_near_trace_pressure_grams as near

head=near.head
critical=head.critical
UP=1.00003
PAD=1.e-65
OLD_SEVEN='f130d31e3590851d604afb1680c4c2c6b29e73374ad89e568daadedc058002e8'
OLD_FIVE='e13468488747cf025ae951947481985cb46f4fae48a168d6b1b752c56fe1f7d1'
ORIGINAL_FIFTEEN='469fd7b391f6451b5a442085af665fcc802d95ed5d27d9eaeee09e04ead06c05'


def record(root,name,checksum=None):
    return json.loads(head.read(root,name,checksum).read_text())


def opposite(data,work,e):
    side=critical.SIDES[e]
    files=[(side+'-cap-physical-data.npz',( '5c6615d51718d27871fb7ebbd093d95793c9642f3af4e8a71b9939157db708d9',
                '7cbae3d8e1dd4bfddcca7c3d3b837c0f3a186e4e964f5abcf4770a154a2c2983')[e],(0,3)),
           (side+'-new-cap-waves.npz',record(work/side,'literal-wave-index.json')['endData'],(3,7)),
           (side+'-expanded-cap-waves.npz',('39e0a5d451bbddca30727e99acbebe384f6c1ed504f4e6b509c6c74c68cb37bd',
                '1b3f2b9a5d4de47eed506db27787085e5ad7b905863f06a644324bf521477660')[e],(7,15))]
    cols=[]
    for filename,sha,(l,r) in files:
        with np.load(head.read(work/side,filename,sha),allow_pickle=False) as f:
            x=f['opposite'][:,:,0]
            if l==0:
                assert data['physicalOrders'][e][:3]==[2,3,4] and x.shape==(129,5)
                x=x[:,2:5]
            else:
                assert f['orders'].tolist()==data['physicalOrders'][e][l:r]
            assert x.shape==(129,r-l) and np.isfinite(x).all()
            cols.append(x)
    return np.column_stack(cols)


def signed_support(receiver, ids, center, radius, P, r, b, tents, shift):
    """Upper bound either sign of -<outer pressure defect, inner height>."""
    count=len(receiver)
    H=abs(receiver)
    hsign=np.sign(receiver)
    # Bounding the actual energy of any remaining receiver v needs only the
    # original literal pressure columns P_i and the shift in H=Lambda+RI.
    # For z in the first 64 slots and g=||v||_H, g^2 <= <Pz+Rz,v>+
    # b|z| ||v|| + (r|z|+||v-z||_tent)g. Include all 129 H coordinates.
    def energy(v):
        vabs=abs(v)
        m=np.linalg.norm(v,axis=0)
        base=np.sqrt(tents@(v*v))
        z=v[:64]
        prod=P[:count,:64]@z
        center_energy=np.sum(prod*v,axis=0)+shift*np.sum(z*z,axis=0)
        guard=1e-9*(np.sum((abs(P[:count,:64])@abs(z))*vabs,axis=0)
                      +abs(shift)*np.sum(z*z,axis=0)+base*base)+PAD
        coeff=UP*(r@abs(z)+np.sqrt(tents[64:]@(v[64:]*v[64:])))+PAD
        scalar=center_energy+UP*(b@abs(z))*m+guard
        estimate=(coeff+np.sqrt(np.maximum(0.,coeff*coeff+4*scalar)))/2
        return np.minimum(base,estimate)*UP+PAD,m*UP+PAD
    ans=[]
    for sign in (-1,1):
        vals=[]
        for j in ids:
            # Choose the kept part of each of the first 64 height moments.
            # Negative box supports are allowed. Each actual split is priced
            # directly, so its selection and the scalar searches need no proof.
            unit=radius[:,j,None]-sign*center[:,j,None]*hsign[:64]
            best=np.full(H.shape[1],np.inf)
            margin=1e-9*((abs(center[:,j])+radius[:,j])@H[:64])+PAD
            def pay(t):
                v=receiver.copy()
                v[:64]=hsign[:64]*t
                g,m=energy(v)
                head_cost=np.sum(unit*(H[:64]-t),axis=0)
                cost=head_cost+UP*(r[j]*g+b[j]*m)+margin
                return np.minimum(best,cost)
            for cut in (0,5,16,32,64):
                t=H[:64].copy();t[:cut]=0.
                best=pay(t)
            for eta in (.25,1.,4.):
                weights=(1+eta)*r[j]**2*tents+(1+1/eta)*b[j]**2
                assert np.min(weights)>0
                alloc=np.maximum(unit,0.)/weights[:64,None]
                lo=np.zeros(H.shape[1])
                hi=np.sqrt(weights@(H*H))+PAD
                fixed=weights[64:]@(H[64:]*H[64:])
                for _ in range(26):
                    mid=(lo+hi)/2
                    t=np.minimum(H[:64],alloc*mid)
                    below=weights[:64]@(t*t)+fixed>mid*mid
                    lo=np.where(below,mid,lo)
                    hi=np.where(below,hi,mid)
                best=pay(np.minimum(H[:64],alloc*hi))
            vals.append(best)
        ans.append(np.array(vals))
    return -ans[0],ans[1]

def price_end(work,measured,e,receiver):
    side=critical.SIDES[e]
    get=lambda folder,name:record(work/folder,name)[side]
    first=get('free','cap-and-wave.json')
    more=get('extra','additional-turn-pressures.json')
    last=get('last','complete-turn-pressures-16-63.json')
    with np.load(head.read(work/'free',side+'-cap-trial-and-all-primitive.npz')) as f:
        parts=[f['rootModelFreePressure']]
    for folder,meta in [('extra',more),('last',last)]:
        with np.load(head.read(work/folder,meta['file'],meta['sha256'])) as f:
            if folder=='extra':
                assert np.array_equal(f['orders'],np.arange(5,16))
                parts.append(f['meanAndCosinePressure'])
                energy=f['energyDual']
            else:
                assert np.array_equal(f['orders'],np.arange(16,64))
                parts.append(f['pressure'])
                r=np.r_[first['energy'],energy,f['energyDual']]
                b=np.r_[measured['nearTraceBreakdown'][e]['wholeMass'],f['massDual']]
    top=max(map(len,parts))
    P=np.column_stack([np.pad(a,((0,top-len(a)),(0,0))) for a in parts])
    assert P.shape[1]==64 and len(P)>=129 and np.min(r)>0 and np.min(b)>0
    ids=measured['physicalOrders'][e]
    trunc=np.linalg.norm(P[129:,ids],axis=0)
    old=np.asarray(measured['originalSourceCosts'][e][1])
    fixed=np.asarray(measured['sourceCosts'][e][1])
    for k,j in enumerate(ids):
        if j<16:
            assert fixed[k]>=min(old[k],b[j]+trunc[k]), 'wrong truncated-pressure inputs'
    PP=P[:64]
    diag=np.diag(PP)+float(critical.R[e])
    x=UP*(r+np.sqrt(r*r+4*(diag+b)+1e-9*(1+abs(diag)+abs(np.diag(PP)))))/2+PAD
    err=UP*(np.outer(x,r)+b[None,:])+1e-11*(1+abs(PP))
    low=np.maximum(PP-err,(PP-err).T)
    high=np.minimum(PP+err,(PP+err).T)
    detail=measured['head'][e]
    C=np.asarray(detail['form']);D=np.asarray(detail['radius'])
    assert C.shape==D.shape==(16,16)
    D=UP*D+1e-11*(1+abs(C))
    low[:16,:16]=np.maximum(low[:16,:16],np.maximum(C-D,(C-D).T))
    high[:16,:16]=np.minimum(high[:16,:16],np.minimum(C+D,(C+D).T))
    assert np.all(low<=high)
    center=(low+high)/2-PP
    radius=UP*(high-low)/2+3e-11*(1+abs(PP)+abs(low)+abs(high))
    hr=abs(receiver)
    tents=np.array([float(critical.tent(e,j)) for j in range(len(receiver))])
    lower=np.full((15,15),-np.inf);upper=-lower
    for K in (0,5,16,32,64):
        h=receiver[:K];tail=hr[K:]
        nominal=-center[:K,ids].T@h
        rem=UP*(radius[:K,ids].T@hr[:K]+1e-10*abs(center[:K,ids]).T@hr[:K]
            +np.outer(r[ids],np.sqrt(tents[K:]@(tail*tail)))
            +np.outer(b[ids],np.linalg.norm(tail,axis=0)))+PAD
        lower=np.maximum(lower,nominal-rem)
        upper=np.minimum(upper,nominal+rem)
    better_low,better_high=signed_support(receiver,ids,center,radius,P,r,b,tents,float(critical.R[e]))
    lower=np.maximum(lower,better_low);upper=np.minimum(upper,better_high)
    assert np.all(lower<=upper)
    return (lower.T,upper.T) if e==0 else (lower,upper)


def compute(work, target):
    data=record(work/'drift','resolved-cap-pressure-heads.json')
    big=record(work/'fifteen','fifteen-physical-entries.json',ORIGINAL_FIFTEEN)
    seven=record(work/'seven','full-additional-physical-entries.json',OLD_SEVEN)
    five=record(work/'original','correlated-full-cap-actions.json',OLD_FIVE)
    assert data['physicalOrders']==big['physicalOrders']
    assert seven['physicalOrders']==[side[:7] for side in big['physicalOrders']]
    end=[opposite(data,work,e) for e in range(2)]
    linear=[price_end(work,data,e,end[1-e]) for e in range(2)]
    firstlo=sum(p[0] for p in linear);firsthi=sum(p[1] for p in linear)
    # Recover the already priced transfer and pressure supports, including the
    # verified mass of the literal P4 pressure past the wave's cutoff at 128.
    sw=record(work/'original','critical-switches.json','be0dffbc3c39feef2d3ece34fc796abf843f02fbc3b1804619e2793b6d71fc20')
    cap=head.read(work/'free','cap-bilinear-test.json',
                  'f597e2049518f2e3000fe0798ba681a78ace43865f22b280bc4ae02751a67313')
    _,oldT,_=critical.prepare(sw,json.loads(cap.read_text()),cap.parent)
    (ws,ss),(wn,sn)=np.asarray(data['truePressureSwitchPrices'])
    T=np.minimum(np.array(oldT,float),UP*.3951*np.minimum(np.outer(ss,wn),np.outer(ws,sn)))
    opts=[]
    for e in range(2):
        r,b=np.asarray(data['sourceCosts'][e])
        q=[]
        for i,j in enumerate(data['physicalOrders'][e][:7]):
            p=head.supports(e,head.price.groups(e,r[i],b[i]),j,data['head'][e])
            f=head.supports(e,near.energy_options(e,r[i],b[i],data['trueEnergyMajorants'][e]),j,data['head'][e])
            q.append(np.concatenate((p,f)))
        opts.append(q)
    far,mid,dbl=np.array(data['updated'])
    dbl[:7,:7]=np.array([[head.price.joint_pressure(T,opts[0][j],opts[1][i])
                          for j in range(7)] for i in range(7)])
    cost=far+mid+dbl
    center=np.array(big['signedCenterOutsideOldBlock'])
    rest=np.array(big['changedCoefficients'])+big['allVolumes']
    center[:7,:7]=seven['signedCenterOutsideOldBlock']
    rest[:7,:7]=np.array(seven['changedCoefficients'])+seven['allVolumes']
    # Original first nine: drop precisely their recorded three pressure prices
    # and the signed first correction. Keep every old signed arithmetic allowance.
    ix=np.s_[2:5,2:5]
    center[:3,:3]=(np.array(five['signedCenter'])-five['firstPressureChange'])[ix]
    oldcap=(np.array(five['firstPressureRadius'])+five['fullCapCap']+np.array(five['midVolumeCap'])
            +sum(np.array(v[1]) for v in five['farSourceVolumeAndCap']))
    rest[:3,:3]=(np.array(five['newRadius'])-.99999*oldcap)[ix]
    assert np.all(rest>=0)
    pad=2e-9*(abs(center)+abs(firstlo)+abs(firsthi)+rest+cost+1)+PAD
    newlo=center+firstlo-UP*(rest+cost)-pad
    newhi=center+firsthi+UP*(rest+cost)+pad
    lo=np.maximum(data['lo'],newlo);hi=np.minimum(data['hi'],newhi)
    assert np.all(lo<=hi) and np.isfinite(lo).all() and np.isfinite(hi).all()
    out={'physicalOrders':data['physicalOrders'],'lo':lo.tolist(),'hi':hi.tolist(),
         'signedFirstLimits':[firstlo.tolist(),firsthi.tolist()],'jointOld49':dbl[:7,:7].tolist()}
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(out,sort_keys=True)+'\n')
    print('SIGNED_PHYSICAL_PRESSURE_INSERTION',json.dumps(out,separators=(',',':')),flush=True)

if __name__=='__main__':
    compute(Path(sys.argv[1]),Path(sys.argv[2]))
