"""Use the actual two-scalar product-torus receipt as the input of the compact finite-step solver."""
import hashlib,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb

import selected_two_scalar_world as old
import actual_compact_physical_gradient as solver
from selected_compact_affine_input import ID,ZIP,KIND,SOURCE_INDEX
from physical_conormal_world import focal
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
        keep=rec['selected'];sel=SOURCE_INDEX
        if keep!=0 or not (sel in rec['candidates'] and rec['independent'][sel][2]>1):raise ArithmeticError('expected a saved incomplete geometric trial')
        with np.load(p/'received_two_scalar_controls.npz') as z:
            if int(z['selected'])!=keep or int(z['denominator'])!=old.profile.DEN:raise ArithmeticError('different returned scale coefficients')
            self.clock=z['clock'].copy();self.bank=z['ticks'][[sel]].copy()
        identity=np.array([0,old.profile.DEN],dtype=np.int64)
        if not np.array_equal(self.bank[0,0],identity) or not np.array_equal(A.bank[0,0],identity):raise ArithmeticError('initial support belongs to a different shape')
        self.ref=A.ref;self.D=A.D;self.Dlo,self.lower_labels=initial_diameter_lower(A)
        proof=A.original.a.proof
        self.original_endpoint_witnesses=dict(signed=[{k:z[k] for k in ('labels','weights','lower') if k in z} for z in proof['signed']],
            terminal_raw_chord_labels=proof.get('terminal_chord_labels'),true_terminal_relative_scales=proof.get('relative_scales'),
            initial_scales=proof.get('physical_s0'))
        self.r=A.r;self.ts=A.ts;self.qh=A.qh;self.g=A.g
        self.mark=[arb(x).lower() for x in rec['signed'][sel]];self.image=arb(rec['image'][sel]).lower()
        self.world=hashlib.sha256(A.world.encode()+self.clock.tobytes()+self.bank[0].tobytes()).hexdigest() if sel else A.world
        self.incumbent=A.world;self.incumbent_marks=rec['signed'][keep];self.incumbent_image=rec['image'][keep];self.phase_one=True;self.peak_budget=max(rec['independent'][keep][:2])
        self.peaks=np.array(rec['source_witness'],copy=True)
        self.required_times=np.unique(np.r_[A.ts,self.clock,(np.arange(91)+.677)/91])
        self.required_material=solver.unique_rows(np.vstack((A.qh,self.peaks[:,1:],points((47,51),.489),points((53,61),.617))))
        # The original five values are retained. Only the missing spatial witness of this one chosen trial is sought.
        times=self.required_times[np.argsort(np.abs(self.required_times-self.peaks[-1,0]))]
        found=None;known=float(rec['independent'][sel][2])
        for q in (self.peaks[:,1:],self.required_material):
            for t in times:
                _,T,_,N=self.frame(t,q,True)
                k,idx=focal(T,N,limit=1);value=float(self.r*np.sqrt(k[0]))
                if value>1+1e-6:
                    found=[float(t),*q[idx[0]]];break
            if found is not None:break
        if found is None:raise ArithmeticError(('missing true saved violation',known))
        self.seed_witness=[known,value,found];self.peaks[-1]=found
        self.anchors=np.vstack((self.peaks[:,1:],[[.13,.21],[.39,.73],[.71,.34],[.84,.89]]))
        self.radius=float(self.D)*.32

    def frame(self,t,q,material=False):
        F,T,n,N,_=self.base.frame(t,q,material)
        d,s=old.profile.interpolate(t,self.clock,self.bank)[0]
        return s*(F+d*n),s*(T+d*N),n,N

    def centers(self,t):return self.frame(t,self.anchors,True)[0]


if __name__=='__main__':
    solver.Source=Actual
    solver.main()
