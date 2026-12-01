"""Explicit rotation rate for the Cartesian correction on labelled material points."""
import hashlib
from pathlib import Path

import numpy as np


def install(C,sliced,rate):
    rate=float(rate)
    if rate not in (1.,1.5):
        raise ValueError('supported correction rates are 1 and 1.5')
    digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    B=C.R.B

    def phase(h):
        a=rate*float(h)
        co,si=np.cos(a),np.sin(a)
        return a,np.array(((co,-si,0.),(si,co,0.),(0.,0.,1.)))

    class Space(C.R.Space):
        basis_rotation_rate=rate

        def identity(self):
            frame='Q(h) Cartesian at u-h' if rate==1. else 'Q(3h/2) Cartesian at u-3h/2'
            return {**super().identity(),'correction_frame':frame,'basis_rotation_rate':rate,
                    'basis_rotation_rate_source':digest}

        def points(self,c,j,x,u,h):
            a,q=phase(h)
            r=self.factors(j,np.asarray(x))[0]
            ang=B.angular(np.asarray(u)-a,self.modes)
            delta=np.einsum('l,xr,uk,lrkc->xuc',self.time([h])[0],r,ang,c,optimize=True)
            return self.parent.six(j,x,u,h)[0]+delta@q.T

        def endpoint_gradient(self,groups,w0,w1):
            out=np.zeros(self.shape)
            for h,weights in ((0.,w0),(self.time_endpoint,w1)):
                a,q=phase(h)
                start=0
                for j,v,u in groups:
                    stop=start+len(u)
                    out+=np.einsum('t,r,uk,uc->trkc',self.time([h])[0],
                        self.factors(j,np.array([v]))[0][0],B.angular(np.asarray(u)-a,self.modes),
                        weights[start:stop]@q,optimize=True)
                    start=stop
                if start!=len(weights):
                    raise ValueError('material endpoint count')
            return out

    class Grid(sliced.Grid):
        def factors_at(self,h):
            if not hasattr(self,'_phase_cache'):
                self._phase_cache={}
            key=float(h)
            if key not in self._phase_cache:
                a,q=phase(key)
                self._phase_cache[key]=([B.angular(self.u-a,self.s.modes,j) for j in range(3)],q)
            return self._phase_cache[key]

    C.R.Space=Space
    sliced.Grid=Grid
