"""Integrate the complete physical derivative on each exterior time panel."""
import argparse
import json
from pathlib import Path
import numpy as np

from r508_material_scalar import Ball, Scalar, root_table, ballstack
from r508_material_inner import J
from r518_pointwise_root_body import angular_matrix
from root_density_derivatives import diff
from nonlinear_optical_root_mass import mag,low,hi,bp
from nonlinear_optical_exterior_mass import field_rows
from p24_turning_shoulders import close_cell

class Angular:
    def __init__(self,Z,N):
        self.Z=Z; self.N=N; self.tab=root_table(N); self.grid=np.arange(N)
        self.rad=np.nextafter(np.pi/N+1e-14,np.inf); self.last=None
        self.bubbles=self.project([Z.ca,Z.cb])

    def project(self,arrays):
        out=[]
        for order in range(5):
            out.append(angular_matrix(arrays,order,self.grid,self.tab,self.N,self.rad))
            if order<4:arrays=[diff(z,order%2==1) for z in arrays]
        return out

    def base(self,i):
        if i!=self.last:
            v,p,_,co=self.Z.data(i)
            self.current=self.project([v,p,*co]);self.last=i
        return self.current

def run(data,metric,side,n,observer=close_cell):
    rows=[r for r in json.loads(metric.read_text()) if r['side']==side]
    z=Scalar(data/'meta.json',data/'jets.bin'); A=Angular(z,n); out={}
    integrals={k:Ball(0.) for k in ('P','DuP','q3','J1','J2','J3','J4')}
    for r in rows:
        l,h,i=r['l'],r['r'],r['i'];dt=Ball(h)-Ball(l)
        if l<z.times[i] or h>z.times[i+1]:raise ValueError('radial piece')
        q,qp,qpp,qppp,u,w0=[bp(r[a]) for a in ('q','qt','q2','q3','u','w')]
        w=J(w0,w0*u,w0*(u*u+q)/2)
        H,B,zeta=observer(field_rows(A,i,l,h),w,J(u,q,qp/2),J(-q,-qp,-qpp/2),out,side,None,r)
        # P on the full negative band, in its physical-time decomposition.
        Q=J(q,qp); Qp=J(qp,qpp); Qpp=J(qpp,qppp)
        hj=J(H.c[0],H.c[1]+zeta*H.c[2]);bj=J(B.c[0],B.c[1]+zeta*B.c[2])
        P=-Qpp/(4*Q*Q)+5*Qp*Qp/(16*Q*Q*Q)-hj*Qp/(4*Q*Q)+bj/Q
        integrals['P']+=dt*mag(P.a[0]);integrals['DuP']+=dt*mag(P.a[1])
        integrals['q3']+=dt*mag(qppp/(4*q*q))
        for j in range(1,5):integrals['J'+str(j)]+=dt*mag(q.recip())**j*(1+1e-12)
    return dict(side=side,N=n,rows=len(rows),**out,integrals={k:hi(b) for k,b in integrals.items()})

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('metric',type=Path)
    p.add_argument('side',type=int);p.add_argument('--angles',type=int,default=256)
    a=p.parse_args(); print(json.dumps(run(a.data,a.metric,a.side,a.angles),sort_keys=True))
