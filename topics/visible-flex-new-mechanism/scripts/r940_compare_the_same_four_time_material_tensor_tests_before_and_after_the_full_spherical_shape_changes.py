"""Evaluate the same freely selected four physical times and frame on each registered, genuinely changed world."""
import json,sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r940_price_an_arbitrary_static_tensor_on_the_registered_direct_spherical_movie_with_exact_four_time_physical_jets as four

dy=four.dy


def frame_value(A,B,r,phi,sign,same):
    p=(1+r*phi.cos())/2;q=r*phi.sin()/2;s=(1-r*phi.cos())/2
    def tr(H):return p*H[0]+2*q*H[1]+s*H[2]
    if same:return tr(A)
    d=[x-y for x,y in zip(A,B)]
    disc=tr(d)**2-(1-r*r)*(d[0]*d[2]-d[1]**2)
    assert disc.upper()>=0
    z=disc.sqrt() if disc>=0 else arb(0).union(disc.upper().sqrt())
    return (tr(A)+tr(B)+sign*z)/2


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    def get(s):return np.load(next(root.rglob(s)))
    first=get('both-physical-ends-interior-and-the-complete-material-path.npz')
    mid=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    charged=get('further-actual-shapes-and-material-maps-from-balanced-frame-loads.npz')
    ref=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    sites=get('actual-four-time-tensor-sites-for-the-next-physical-step.npz')
    field=mid['field'];ca=np.array([first[k] for k in ('initial','terminal','middle')])
    axes=first['axes'];ax=[[dy(x) for x in v] for v in axes];bank=four.angular.polynomials(int(np.sqrt(field.shape[1]))-1)
    histories=[]
    for label,physical,extra,offset in [('certified original',ca,None,0.),('repaired parallel',mid['physical'],mid['extra'],float(mid['offset'])),('balanced physical step',charged['physical'],charged['material'],float(charged['offset']))]:
        A=physical.copy();allf=four.bridge.mass.build_samples(axes,np.vstack((A,ref['coeff'][[0]])))
        Fa,Fb,Fm,F0=[allf[:,:,i] for i in range(4)];(Ar,Mr),_,_=four.initial.price.true_moments(F0)
        E0=Mr*Mr-4*arb.pi()*Ar;off=dy(float(bal['offset']))+dy(offset);moments={};values=[]
        for selected in range(min(cfg['proof'],len(sites['rays']))):
            n=four.normalized([dy(x) for x in sites['rays'][selected]]);lat=(n[0]**2+n[1]**2).sqrt()
            frame=[[n[2]*n[0]/lat,n[2]*n[1]/lat,-lat],[-n[1]/lat,n[0]/lat,arb(0)]]
            r,phi=[dy(x) for x in sites['frames'][selected]];assert r>=0 and r<=1
            ids=[int(x) for x in sites['ids'][selected]];H={}
            for index in set(ids):
                t=float(sites['times'][index]);tt=dy(t)
                if index not in moments:
                    (Ar,Mr0),_,_=four.initial.price.true_moments((1-t)*Fa+t*Fb+4*t*(1-t)*Fm)
                    sc=(E0/(Mr0*Mr0-4*arb.pi()*Ar)).sqrt()
                    moments[index]=(sc,off+(Mr-sc*Mr0)/(4*arb.pi()))
                ray,tang=four.material(field,tt,n,frame,bank,extra)
                coeff=[(1-tt)*dy(a)+tt*dy(b)+4*tt*(1-tt)*dy(c) for a,b,c in zip(*A)]
                H[index]=four.physical_gram(coeff,ax,ray,tang,*moments[index])
            a,b,c,d=ids;U=frame_value(H[a],H[b],r,phi,1,a==b);V=frame_value(H[c],H[d],r,phi,-1,c==d)
            assert U>0 and V>0
            price=(U-V)/(U+V)
            values.append(price)
            print('FIXED MATERIAL FRAME ON CHANGED WORLD',label,selected,ids,str(price),flush=True)
        histories.append(values)
    changes=[[str(x-y) for x,y in zip(histories[i],histories[i+1])] for i in (0,1)]
    print('STRICT CHANGES IN IDENTICAL MATERIAL-TENSOR TESTS',changes,flush=True)
    (out/'three-worlds-with-the-same-material-frame-and-clock-tests.json').write_text(json.dumps(dict(prices=[[str(x) for x in w] for w in histories],decreases=changes)))
if __name__=='__main__':main()
