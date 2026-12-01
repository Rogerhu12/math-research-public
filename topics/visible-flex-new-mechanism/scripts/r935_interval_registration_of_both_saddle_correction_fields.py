"""Exact polynomials at the eight labelled endpoints and both marked-center initial velocities."""
from fractions import Fraction as Q
from mpmath import iv
from r935_interval_material_amplitudes_on_rolled_saddle_faces import exact
from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import EXACT,HEIGHT


def certificate(W,q,canonical,analytic):
    def F(v):return Q.from_float(float(v))
    def I(v):return iv.mpf(v.numerator)/v.denominator
    def polynomial(c,x,y):
        val=Q(0)
        for row in c[::-1]:
            z=Q(0)
            for k in row[::-1]:z=y*z+F(k)
            val=x*val+z
        return val
    phase=F(W.phase)
    def extra(mode,x,y,sg,canonical):
        side=0 if sg==1 else 1;off=W.n_orig+side*W.np
        row=q[off:off+W.np]
        rates=([1]*W.nv+[0]*(W.np-W.nv) if mode=='initial_velocity' else
               [1]*(W.nv+len(W.pairs))+[0]*(W.nt-1)+[1])
        v=[sum(F(a)*polynomial(p[i],x/3,y/3) for a,r,p in zip(row,rates,W.polys[side]) if r and a!=0)
           for i in range(3)]
        if mode=='endpoint':
            ang=sg*I(phase)*iv.pi/2;c=iv.cos(ang);s=iv.sin(ang)
            dx,dy=c*I(v[0])-s*I(v[1]),s*I(v[0])+c*I(v[1])
        else:dx,dy=I(v[0]),I(v[1])
        p=[dx,dy,I(v[2])];h=sg*(Q(EXACT['face_height']) if canonical else F(HEIGHT))
        qs=q[W.n_orig+2*W.np:].reshape(2,-1,3)
        for idx,(center,radius) in enumerate(W.centers):
            rr=F(radius);inv=(1/rr**2 if canonical else F(1./radius**2))
            v=max(Q(0),1-inv*((x-F(center[0]))**2+(y-F(center[1]))**2+(h-F(center[2]))**2))**4
            for i in range(3):
                coeff=F(qs[0,idx,i])+(4*F(qs[1,idx,i]) if mode=='initial_velocity' else 0)
                p[i]+=I(v*coeff)
        return p
    return exact(W.parent,W.oq+q[:W.n_orig],canonical,analytic,extra,Q(W.cfg['certified_initial_diameter_upper_rational']))
