"""Use radial Bernstein spans to guard a whole finite material chart, retaining the previous coefficients."""
import numpy as np
import r938_apply_registered_chord_length_constraints_to_both_physical_endpoints_and_both_inverse_material_coordinates as exchange


class Chart:
    def __init__(self,w,cuts=96):
        self.world=w
        B=w.Bx.B;knots=np.unique(B.t)
        for node in knots[1:-1]:
            needed=B.k-int(np.sum(B.t==node))
            if needed>0:B=B.insert_knot(node,needed)
        self.control=np.array([B.c[5*i:5*i+6] for i in range(len(knots)-1)])
        self.derivative=5*np.diff(self.control,axis=1)/np.diff(knots)[:,None,None]
        self.mid=(np.arange(cuts)+.5)*np.pi/(2*cuts)
        self.radius=np.pi/(4*cuts)

    def interval(self,coeff,B,radial_order,angular_order):
        base=self.derivative if radial_order==1 else self.control
        waves=np.sin if B.odd else np.cos
        C=(base@coeff.reshape(base.shape[-1],len(B.freq)))*(B.freq**angular_order)
        V=waves(self.mid[:,None]*B.freq+angular_order*np.pi/2)
        val=C@V.T
        error=(abs(C)@B.freq)*self.radius
        # Include a cushion for ordinary double spline knot insertion and trigonometry.
        error+=2e-11*(1+np.sum(abs(C),axis=-1))
        return (val-error[:,:,None]).min(axis=1),(val+error[:,:,None]).max(axis=1)

    def read(self,y):
        w=self.world
        A,B=self.interval(y[w.ns:w.ns+w.nx],w.Bx,1,0),self.interval(y[w.ns:w.ns+w.nx],w.Bx,0,1)
        C,D=self.interval(y[w.ns+w.nx:],w.Bu,1,0),self.interval(y[w.ns+w.nx:],w.Bu,0,1)
        E=[np.maximum(abs(a),abs(b)) for a,b in (A,B,C,D)]
        change=np.sqrt(sum(a*a for a in E)).max()
        qx=1+A[0];av=1+D[0]
        diag=np.minimum.reduce([(1+a)*(1+d) for a in A for d in D])
        cross=np.maximum.reduce([b*c for b in B for c in C])
        return dict(lipschitz_upper=float(change),radial_derivative_lower=float(qx.min()),
                    angular_derivative_lower=float(av.min()),determinant_lower=float((diag-cross).min()))


class Grid(exchange.Grid):
    def __init__(self,*args,comparison):
        super().__init__(*args,comparison=comparison)
        pairs=self.registered_pairs
        for x0,u0,x1,u1 in comparison['saved_positions']:
            def index(x,u):
                dif=abs(self.s-x)+abs((self.ph-u+np.pi)%(2*np.pi)-np.pi)
                j=int(np.argmin(dif))
                if dif[j]>2e-11:raise ValueError('The exact previous chord witness left the proposed grid')
                return j
            pairs.i=np.r_[pairs.i,index(x0,u0)]
            pairs.j=np.r_[pairs.j,index(x1,u1)]
