#!/usr/bin/env python3
"""Physical weak derivatives of marked two-rim energies on the full nonlinear torus position."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.linalg import solve
HERE=Path(__file__).resolve().parent

def module(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

cylinder=module("3f95_strong_99958_cylinder_energies")

def edges(p,manifest):
    # Quadrature boundaries, including every native block that can enter a
    # nonzero physical position window. Coalesce only numerically coincident
    # subdivisions for this floating-point observer.
    L=p.port.length
    cuts=list(np.linspace(0,1,177))+list(np.linspace(0,1,97))+list(np.linspace(0,1,25))
    cuts.extend(.25*np.linspace(0,1,25))
    cuts.extend([.44,.0001/L,1-.0001/L,.0001/(3*L),1-.0001/(3*L)])
    for a in (.015,.085,.103,.185,.205,.245,.315):cuts.append(a/L)
    for s in json.loads(Path(manifest).read_bytes())["s"]:
        if .7292<s<.7292+.315:cuts.append((s-.7292)/L)
    out=[0.]
    for a in sorted(cuts):
        if a-out[-1]>2e-12 and a<1-2e-12:out.append(float(a))
    return np.array(out+[1.])

class Marked:
    def __init__(self,peak,p,shape,manifest,order=3,angles=769):
        self.peak,self.shape=peak,shape
        self.D=peak.D
        self.p=p
        def target(t):
            return np.concatenate([p.frozen(t[i:i+6]) for i in range(0,len(t),6)])
        self.mesh,self.t=cylinder.Cylinder.from_frozen(edges(p,manifest),p.port.length,target,
                   order=order,angles=angles,modes=(3,6,9,15,24))
        u=self.mesh.u;nt=len(self.t)
        self.V=np.empty((nt,len(u),3));self.U=np.empty_like(self.V)
        for i in range(0,nt,4):
            j=peak.X.field(p,self.t[i:i+4],u)
            self.V[i:i+4]=j[1];self.U[i:i+4]=j[2]
        self.factors={}
        n,m=shape[0]+1,(shape[1]-2)//3
        ch=[(a,3*k) for k in range(m+1) for a in range(3) if k or a!=1]
        for a,b in ((1,0),(0,1)):
            self.factors[a,b]=(self.D.base.radial(self.t,n,a)/p.port.length**a,self.D.base.angular(ch,u,b))
        initial=self.matrix(self.V,self.U)
        queries=self.mesh.probes(initial)
        vals=self.mesh.fixed_values(initial,queries)
        order=np.argsort(-vals);chosen=[]
        for i in order:
            q=queries[i]
            if q["side"] not in [queries[j]["side"] for j in chosen] or len(chosen)<2:chosen.append(i)
        for i in order:
            if i not in chosen and len(chosen)<6:chosen.append(i)
        self.queries=[queries[j] for j in chosen];self.start=vals[chosen]
        self.old=float(self.signal(initial));self.bound=max(self.old,1e-6)
        self.jac=self.mesh.project(self.V,self.U,self.queries,self.factors)
        self.resolution=[nt,len(u)];self.initial_matrix=initial

    def matrix(self,v,u):
        dot=lambda a,b:np.einsum("tuk,tuk->tu",a,b,optimize=True)
        return self.mesh.matrices(dot(v,v),dot(v,u),dot(u,u))

    @staticmethod
    def signal(m):
        return max(0.,1-np.linalg.eigvalsh(m["upper"])[0],np.linalg.eigvalsh(m["lower"])[-1]-1)

    def tangents(self,c):
        def add(base,pair):
            r,a=pair
            return base+np.einsum("tk,uik->tui",r@c,a,optimize=True)
        return add(self.V,self.factors[1,0]),add(self.U,self.factors[0,1])

    def values(self,c):
        m=self.matrix(*self.tangents(c))
        return self.mesh.fixed_values(m,self.queries),float(self.signal(m))

    def normal_separation(self,c,factors,radius=.115):
        # A positive value would exclude the new point from an old surface
        # of reach at least radius, after an outward point evaluation. Here
        # all numbers are ordinary true-field samples for later certification.
        r0=self.factors[0,1][0];a0=self.factors[1,0][1]
        result={str(a):dict(gap=0.,t=None,u=None) for a in factors}
        for i in range(0,len(self.t),8):
            sl=slice(i,i+8)
            displacement=np.einsum("tk,uik->tui",r0[sl]@c,a0,optimize=True)
            normal=np.cross(self.U[sl],self.V[sl])
            normal/=np.linalg.norm(normal,axis=2)[:,:,None]
            projection=np.einsum("tui,tui->tu",normal,displacement)
            square=np.einsum("tui,tui->tu",displacement,displacement)
            for a in factors:
                gap=2*radius*abs(a*projection)-a*a*square
                ti,uj=np.unravel_index(np.argmax(gap),gap.shape)
                if gap[ti,uj]>result[str(a)]["gap"]:
                    result[str(a)]=dict(gap=float(gap[ti,uj]),t=float(self.t[i+ti]),u=float(self.mesh.u[uj]),
                        normal_component=float(a*projection[ti,uj]),norm_squared=float(a*a*square[ti,uj]),
                        old_unit_normal=normal[ti,uj].tolist(),displacement=(a*displacement[ti,uj]).tolist())
        return result

    def directions(self):
        # Integrate all marked rows on the actual full field first. The
        # 22-span, 14-mode subspace is nested in the 176-span physical spline.
        n,m=22,14;N=self.shape[0]+1;nc=3*m+2
        knots=np.r_[[0.]*5,np.linspace(0,1,N+1),[1.]*5]
        t=np.array([knots[j+1:j+6].mean() for j in range(len(knots)-6)])[3:-3]
        tr=solve(self.D.base.radial(t,N,0),self.D.base.radial(t,n,0))
        points=np.unique(np.r_[np.linspace(0,1,45),(np.arange(67)+.347)/67])
        transfer_residual=[]
        for a in range(3):
            coarse=self.D.base.radial(points,n,a)
            fine=self.D.base.radial(points,N,a)@tr
            transfer_residual.append(float(np.max(abs(fine-coarse))/max(1.,np.max(abs(coarse)))))
        if max(transfer_residual)>2e-9:raise ArithmeticError(("The physical two-jet transfer changed",transfer_residual))
        J=np.einsum("fn,qfc->qnc",tr,self.jac[:,:,:nc],optimize=True)
        desc=[(a,3*k) for k in range(m+1) for a in range(3) if k or a!=1]
        family=SimpleNamespace(nw=n,cap=1.,L=self.p.port.length,desc=desc,br=self.D.base)
        H=self.peak.green.RadialRiesz(family,.035);Z=H.inverse_rows(J)
        G=J.reshape(len(J),-1)@Z.reshape(len(J),-1).T;g=np.diag(G)
        if np.any(g<=0) or np.max(abs(G-G.T))>2e-9*np.max(g):
            raise ArithmeticError("Invalid physical marked Riesz Gram")
        chosen=[];out=[]
        for i in range(len(J)):
            if any(abs(G[i,j])>.985*np.sqrt(g[i]*g[j]) for j in chosen):continue
            a=np.zeros(self.shape);scale=max(2e-6,min(7e-5,abs(self.start[i])))
            a[:,:nc]=-(scale/g[i])*(tr@Z[i]);mag=np.max(abs(a))
            if mag>.0008:a*=.0008/mag
            chosen.append(i);out.append(a)
        h=sum((a/(i+1) for i,a in enumerate(out)),np.zeros(self.shape))*.2
        fd=(self.values(.02*h)[0]-self.values(-.02*h)[0])/.04
        ref=np.einsum("qrc,rc->q",self.jac,h,optimize=True)
        error=float(np.max(abs(fd-ref)))
        if error>max(2e-9,2e-4*np.max(abs(ref))):
            raise ArithmeticError(("Actual marked position derivative differs",error,fd,ref))
        self.peak.emit("real_marked_physical_directions",target=self.p.frozen.identity,
          parent=self.p.result["selected_field"],quadrature=self.resolution,modes=list(self.mesh.modes),
          conformal_width=self.mesh.length,full_matrix_positive_obstruction=self.old,
          test_sides=[a["side"] for a in self.queries],held_values=self.start.tolist(),
          physical_columns=len(out),finite_difference_error=error,band_check=H.norm_fixture,
          independent_nested_two_jet_transfer=transfer_residual)
        return out
