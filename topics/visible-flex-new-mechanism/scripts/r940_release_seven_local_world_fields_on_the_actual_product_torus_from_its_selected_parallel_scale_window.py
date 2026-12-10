"""Use the actual two-scalar product-torus receipt as the input of the compact finite-step solver."""
import hashlib,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb

import selected_two_scalar_world as old
import actual_compact_physical_gradient as solver
from selected_compact_affine_input import ID,ZIP,KIND
from endpoint_conformal_proof import transformed,at,BDEN,DEN
from joint_period_physical_torus_step import points,Basis,SH


def initial_diameter_lower(raw):
    # Material changes cover the full torus. A raw coordinate pair therefore gives a true diameter lower bound.
    A=raw.original.a
    q=points((29,33),.43);P=A.K[0]
    bnet=A.g['maps']['centers'][0];delta=int(A.g['maps']['denominator'])
    if delta!=BDEN:raise ArithmeticError('unexpected conformal world denominator')
    b=bnet.astype(float)/delta
    X=Basis(q,*SH,0).jets(P/DEN)[:,0];z=np.sum(X*X,axis=1);w=1-2*X@b+z*(b@b)
    Y=(X-z[:,None]*b)/w[:,None]
    i=0
    for _ in range(6):
        j=i;i=int(np.argmax(np.sum((Y-Y[j])**2,axis=1)))
    bb=[arb(int(x))/delta for x in bnet]
    a=np.array(transformed(at(P,q[i],DEN),bb),object);v=a-transformed(at(P,q[j],DEN),bb)
    scale=arb(A.proof['physical_s0'][0]).lower()
    d=((v@v).sqrt()*scale).lower()
    if not d>0 or not d<=raw.D:raise ArithmeticError('wrong initial support scale')
    return d,[q[i].tolist(),q[j].tolist()]


class Actual:
    def __init__(self,p):
        got=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/'received_two_scalar_profile.json').read_text())
        if KIND!='free_profile' or got['run']!=ID or got['sha256']!=ZIP or rec['parent']!=old.ID:raise ArithmeticError('wrong free profile')
        class ParentFiles:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':old.ID,'sha256':old.ZIP}))
                return p/k
            def __getattr__(self,k):return getattr(p,k)
            def __fspath__(self):return str(p)
        self.base=old.Current(ParentFiles());A=self.base
        if A.world!=rec['world'] or A.ref.sha!=rec['target']:raise ArithmeticError('wrong two-window field')
        sel=rec['selected']
        with np.load(p/'received_two_scalar_controls.npz') as z:
            if int(z['selected'])!=sel or int(z['denominator'])!=old.profile.DEN:raise ArithmeticError('different returned scale coefficients')
            self.clock=z['clock'].copy();self.bank=z['ticks'][[sel]].copy()
        identity=np.array([0,old.profile.DEN],dtype=np.int64)
        if not np.array_equal(self.bank[0,0],identity) or not np.array_equal(A.bank[0,0],identity):raise ArithmeticError('initial support belongs to a different shape')
        self.ref=A.ref;self.D=A.D;self.Dlo,self.lower_labels=initial_diameter_lower(A)
        self.r=A.r;self.ts=A.ts;self.qh=A.qh;self.g=A.g
        self.mark=[arb(x).lower() for x in rec['signed'][sel]];self.image=arb(rec['image'][sel]).lower()
        self.world=hashlib.sha256(A.world.encode()+self.clock.tobytes()+self.bank[0].tobytes()).hexdigest() if sel else A.world
        self.peaks=np.asarray(rec['source_witness']);self.anchors=np.vstack((self.peaks[:,1:],[[.13,.21],[.39,.73],[.71,.34],[.84,.89]]))
        self.radius=float(self.D)*.32

    def frame(self,t,q,material=False):
        F,T,n,N,_=self.base.frame(t,q,material)
        d,s=old.profile.interpolate(t,self.clock,self.bank)[0]
        return s*(F+d*n),s*(T+d*N),n,N

    def centers(self,t):return self.frame(t,self.anchors,True)[0]


if __name__=='__main__':
    solver.Source=Actual
    solver.main()
