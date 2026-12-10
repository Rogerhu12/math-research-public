"""Explore joint parallel and scale windows on a restored physical torus and its fixed tensor."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb

import equal_area_full_parallel_family as profile
import repair_denser_postwindow as direct
from balance_signed_scale import choose
from selected_signed_profile import ID,ZIP

RECEIPT='the_actual_area_normalized_parallel_and_similarity_profiles_of_the_full_radius_torus.json'
TICKS='the_equal_area_parallel_time_profiles_and_their_actual_selected_controls.npz'


class Current:
    def __init__(self,p):
        got=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/RECEIPT).read_text())
        if got['run']!=ID or got['sha256']!=ZIP or rec['parent']!=direct.ID:
            raise ArithmeticError('different signed parallel data')
        class ParentFiles:
            def __truediv__(self,name):
                if name=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':direct.ID,'sha256':direct.ZIP}))
                return p/name
            def __fspath__(self):
                return str(p)
            def __getattr__(self,name):
                return getattr(p,name)
        self.original=direct.Current(ParentFiles());base=self.original
        self.ts,self.g,self.ref,self.qh,self.D,self.r,self.Dlo=base.ts,base.g,base.ref,base.qh,base.D,base.r,base.Dlo
        self.hot=base.hot.copy()
        if self.ref.sha!=rec['target'] or base.world!=rec['world']:raise ArithmeticError('wrong original world or tensor')
        chosen=rec['selected']
        with np.load(p/TICKS) as z:
            if int(z['selected'])!=chosen or int(z['denominator'])!=profile.DEN:raise ArithmeticError('wrong profile coefficients')
            self.clock=z['clock'].copy();self.bank=z['ticks'][[chosen]].copy()
        self.world=hashlib.sha256((base.world+' '+str(ID)).encode()+self.bank.tobytes()).hexdigest()
        self.sig=[arb(v).lower() for v in rec['signed'][chosen]];self.img=arb(rec['image'][chosen]).lower()
        self.phase_one=not chosen and rec['independent'][chosen][2]>=1.
        self.pickup=dict(source=ID,previous_world=base.world,previous_choice=chosen,continuous_profile=self.world)

    def frame(self,t,q,registered=False):
        F,T,n,N,S=self.original.frame(t,q,registered)
        d,scale=profile.interpolate(t,self.clock,self.bank)[0]
        return scale*(F+d*n),scale*(T+d*N),n,N,SimpleNamespace(X=scale*S.X)


def optimize(A,clock):
    sites=profile.unique_rows(np.vstack((profile.points((39,43),.657),A.qh[::9],A.g['BG'].x[::7],A.hot[:,1:])))
    small=profile.points((39,43))
    H=A.ref.at(sites)
    specs=[(.9994,.020,True),(.997,.020,True),(.9994,.032,False),(.996,.032,False),(.9994,0.,True)]
    options=np.zeros((len(specs)+1,len(clock),2),dtype=np.int64);options[:,:,1]=profile.DEN
    integrals=[];data=[];anchors=np.r_[0.,A.ts[[140,328]],1.]
    for j,t in enumerate(clock):
        _,T,_,N,_=A.frame(t,small)
        integrals.append(profile.integrals(T,N))
        F,T,n,N,S=A.frame(t,sites,True)
        sl=profile.Slice(F,T,n,N,S.X,H,A.r)
        details=[]
        for i,(guard,width,pin) in enumerate(specs,start=1):
            if t==0:
                details.append([0.,1.,0.,0.,0,0.]);continue
            end=t==1.
            mark=(min(map(float,A.sig)),float(A.img),None,float(A.D)) if end else None
            locked=end or (pin and np.any(anchors==t))
            interval=(0.,0.) if locked else (-width,width)
            err,d,s,lb,count=choose(sl,interval,(.87,1.23),mark,guard)
            if np.isfinite(err):
                ticks=np.rint(profile.DEN*np.array([d,s])).astype(np.int64)
                options[i,j]=ticks
                d,s=ticks/profile.DEN
                check=sl.price(d,s)
                if abs(err-check[:2].max())>1e-7 or check[2:].max()>1+1.e-6:
                    raise ArithmeticError(('independent signed window evaluation',t,err,check))
                details.append([d,s,err,lb,count,check[2:].max()])
            else:details.append([0.,1.,-1.,lb if np.isfinite(lb) else -1.,count,-1.])
        data.append(details)
    return options,np.asarray(integrals),np.asarray(data),integrals[0][0]


if __name__=='__main__':
    profile.ID=ID
    profile.optimize=optimize
    profile.main(Current)
