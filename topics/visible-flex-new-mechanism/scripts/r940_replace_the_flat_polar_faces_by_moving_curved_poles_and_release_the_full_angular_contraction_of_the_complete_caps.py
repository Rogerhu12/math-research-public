"""Physical point poles and angular curvature-measure splitting on four whole disks."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
from r940_finish_the_actual_mixed_cauchy_shoulder_by_a_whole_curved_disk_and_compare_its_boundary_registered_harmonic_tensors import Cap, R, H, EY, harmonic


class PointCap(Cap):
    def configure_spacer(self, length_scale, slack):
        self.length_scale=length_scale
        self.final_slope=float(self.q.min()-slack)
        # Differentiate the physical input Cauchy curve directly at the join.
        S=self.parent_field
        k,m=S[:,0],S[:,1]
        E,V,N=S[:,5:8],S[:,8:11],S[:,11:14]
        J=1+self.L*(.16*.20**3/6-.20**4/12)
        Ns=J[:,None]*(k[:,None]*E+m[:,None]*V)
        Gs=J[:,None]*E-R*Ns
        self.zcp=Gs[:,1]/self.phis
        d=np.hypot(N[:,0],N[:,2])
        self.qp=-Ns[:,1]/(d**3*self.phis)
        self.boundary_measure=np.sum(Gs*self.tang,axis=1)
        if np.min(self.q-self.final_slope+self.w*length_scale)<=0:
            raise ArithmeticError('height concavity is not retained throughout the spacer')

    def spacer_fields(self,z):
        d=z-self.zc
        L=self.length_scale
        Q=self.final_slope
        x=d/L
        e=np.exp(-x)
        a=(1+x)*e
        b=d*e
        A=L*(2-(x+2)*e)
        B=L**2*(1-(x+1)*e)
        q=Q+(self.q-Q)*a+self.w*b
        wz=e*(self.w-(self.q-Q+L*self.w)*x/L)
        h=self.h+Q*d+(self.q-Q)*A+self.w*B
        hp=self.ht+(self.q-q)*self.zcp+self.qp*A+self.wp*B
        qp=self.qp*a+self.wp*b-wz*self.zcp
        # q_zz = h_zzz.  Partial-phi at fixed z includes the moving datum z_c.
        qzz=e*((self.q-Q+L*self.w)*(x-1)/L**2-self.w/L)
        wp=e*((1-x)*self.wp-x*self.qp/L)-qzz*self.zcp
        return h,q,hp,qp,wz,wp

    def section_measure(self,h,hp):
        return self.boundary_measure+self.phis*(h-self.h+self.dp(hp-self.ht))

    def split(self, h, hp, u):
        """Green kernel of (1+d_phi^2) on centrally symmetric support functions."""
        co = self.n[:, 0]
        si = self.n[:, 2]
        mass = self.section_measure(h,hp)
        n = self.N // 2
        # Symmetrize quadrature only for the split. Keep h2=h-h1 and hp2=hp-hp1 exactly.
        # Antiperiodicity of sin and cos at each half-period endpoint.
        def half(v):
            first = (v[:n] - v[n:]) / 2
            return cumulative_trapezoid(np.r_[first, -first[0]],
                                        dx=self.P / self.N, initial=0)
        A = half(co * mass * u)
        B = half(si * mass * u)
        a = 2*A[:-1]-A[-1]
        b = 2*B[:-1]-B[-1]
        h1 = (si[:n]*a-co[:n]*b)/2
        d1 = (co[:n]*a+si[:n]*b)/2
        return np.tile(h1,2), np.tile(d1,2), float(mass.min())

    def mesh(self, length, params, nr):
        lo, hi, amp, angle, zeta, length_scale, slack = params
        self.configure_spacer(length_scale,slack)
        phi = np.arctan2(self.n[:, 2], self.n[:, 0])
        c = np.cos(phi-angle)
        s = np.sin(phi-angle)
        p0 = R*H+4*.08**2
        aa = (p0*np.exp(zeta)-R*H)/4
        bb = (p0*np.exp(-zeta)-R*H)/4
        D = np.sqrt(aa*c*c+bb*s*s)
        Dp = (bb-aa)*s*c/D
        u = (1+amp*(c*c-s*s))/2
        qmin = np.inf
        wmax = -np.inf
        support = np.inf
        rings=[]
        def add(h, hp, z, q):
            nonlocal support
            na = 1/np.hypot(1,q)
            normal = na[:,None]*(self.n-q[:,None]*EY)
            core = h[:,None]*self.n+hp[:,None]*self.tang+z[:,None]*EY
            world = core+R*normal
            support = min(support,float(np.sum(normal*(world+.1*EY-.82*normal),axis=1).min()))
            rings.append(world)
        for a in np.unique(np.r_[np.linspace(0,1,max(12,nr//3)+1),np.linspace(0,min(1,8*length_scale/(length+.002)),12)]):
            z=self.zc+(self.zb+length-self.zc)*a
            h,q,hp,qphi,wz,_=self.spacer_fields(z)
            # At varying z(s), remove the chain-rule term for the constant-height derivative.
            dzds=(1-a)*self.zcp*self.phis
            qmin=min(qmin,float((self.section_measure(h,hp)-qphi*dzds).min()))
            add(h,hp,z,q)
        h0,q,hp0,qp,w_end,wp_end=self.spacer_fields(np.full(self.N,self.zb+length))
        C=h0-D+H*q
        Cp=hp0-Dp+H*qp
        c1,cp1,rhoc=self.split(C,Cp,u)
        c2=C-c1
        cp2=Cp-cp1
        for v in np.linspace(0,1,nr+1)[1:-1]:
            x=np.sin(np.pi*v/2)
            y=np.sqrt((1-x)*(1+x)*(1+x*x)*(1+x**4))
            dy=-4*x**7/y
            ddy=-28*x**6/y-16*x**14/y**3
            a=np.clip((x-.25)/.25,0,1)
            chi=1-a**3*(10-15*a+6*a*a)
            dchi=-120*a*a*(1-a)**2
            ddchi=-960*a*(1-a)*(1-2*a)
            f=.5*H**2*x*x*chi
            fx=.5*H**2*(2*x*chi+x*x*dchi)
            fxx=.5*H**2*(2*chi+4*x*dchi+x*x*ddchi)
            h=D*y+c1*(1-x**lo)+c2*(1-x**hi)+H*q*(x-1)+f*w_end
            hp=Dp*y+cp1*(1-x**lo)+cp2*(1-x**hi)+H*qp*(x-1)+f*wp_end
            hx=D*dy-c1*lo*x**(lo-1)-c2*hi*x**(hi-1)+H*q+fx*w_end
            hxx=D*ddy-c1*lo*(lo-1)*x**(lo-2)-c2*hi*(hi-1)*x**(hi-2)+fxx*w_end
            qmin=min(qmin,float((self.section_measure(h,hp)).min()))
            wmax=max(wmax,float((hxx/H**2).max()))
            add(h,hp,np.full(self.N,self.zb+length+H*x),hx/H)
        center=len(rings)*self.N
        rings.append((self.zb+length+H+R)*EY)
        V=np.vstack(rings)
        I=np.arange(center-self.N).reshape(-1,self.N)
        J=np.roll(I,-1,axis=1)
        B=np.arange(center-self.N,center)
        T=np.vstack([np.column_stack([I.ravel(),J.ravel(),(I+self.N).ravel()]),
                     np.column_stack([J.ravel(),(J+self.N).ravel(),(I+self.N).ravel()]),
                     np.column_stack([B,np.roll(B,-1),np.full(self.N,center)])])
        self.diagnostics.update(minimum_spatial_support=support,minimum_section_speed=qmin,
          max_spacer_second_height=float(self.w.max()),max_bowl_second_height=wmax,
          minimum_curvature_measure_of_unsplit_core=rhoc,
          analytic_pole_K=(H/p0)**2,pole_principal_curvatures=[H/(4*aa+R*H),H/(4*bb+R*H)])
        return V,T


def intrinsic_harmonic(V, T, N, nobs):
    """Re-triangulate the same PL length space; its new edges are intrinsic lengths."""
    import igl
    from matplotlib.tri import Triangulation
    from scipy.sparse.linalg import splu
    L, ell, F=igl.intrinsic_delaunay_cotmatrix(V,np.ascontiguousarray(T,dtype=np.int64))
    L=(-L).tocsc()
    L.sum_duplicates()
    ang=2*np.pi*np.arange(N)/N
    circle=np.column_stack([np.cos(ang),np.sin(ang)])
    UV=np.vstack([circle,splu(L[N:,N:]).solve(-L[N:,:N]@circle)])
    tri=UV[F]
    d1=tri[:,1]-tri[:,0]
    d2=tri[:,2]-tri[:,0]
    jac=d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0]
    diag=dict(flips_or_collapses=int(np.sum(jac<=0)),minimum_chart_jacobian=float(jac.min()),
              polygon_area_over_pi=float(jac.sum()/(2*np.pi)),
              changed_face_rows=int(np.sum(np.any(F!=T,axis=1))))
    if jac.min()<=0:
        return diag,None,UV,F,ell
    u=ell[:,2]**2
    w=ell[:,1]**2
    v=(u+w-ell[:,0]**2)/2
    # Inverse of the affine chart and the original intrinsic physical Gram.
    ix=d2[:,1]/jac; iy=-d2[:,0]/jac
    jx=-d1[:,1]/jac;jy=d1[:,0]/jac
    g=np.column_stack([u*ix*ix+2*v*ix*jx+w*jx*jx,
                       u*ix*iy+v*(ix*jy+iy*jx)+w*jx*jy,
                       u*iy*iy+2*v*iy*jy+w*jy*jy])
    finder=Triangulation(UV[:,0],UV[:,1],F).get_trifinder()
    a=(np.arange(2*nobs)+.5)/nobs-1
    x,y=np.meshgrid(a,a)
    m=x*x+y*y<.999**2
    j=finder(x[m],y[m])
    if j.min()<0: raise ArithmeticError('canonical observation outside the mapped disk')
    return diag,g[j],UV,F,ell


def relative(G,B):
    a,b,c=G.T
    d,e,f=B.T
    D=d*f-e*e
    A=a/d
    B12=(b-a*e/d)/np.sqrt(D)
    C=(c-2*b*(e/d)+a*(e/d)**2)*d/D
    h=(A+C+np.hypot(A-C,2*B12))/2
    l=(a*c-b*b)/(D*h)
    w=np.sqrt(D)
    ell=np.maximum(abs(np.log(h)),abs(np.log(l)))
    return dict(max_log=float(ell.max()),rms_log=float(np.sqrt(np.average(ell**2,weights=w))),
                trace=float(np.average((A+C)/(2*np.sqrt(h*l))-1,weights=w)),
                min_relative=float(l.min()),max_relative=float(h.max()))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('cfg');ap.add_argument('--input',type=Path);ap.add_argument('--out',type=Path)
    args=ap.parse_args()
    cfg=json.loads(Path(args.cfg).read_text())
    rec=json.loads((args.input/'summary.json').read_text())
    args.out.mkdir(exist_ok=True)
    out=[]
    idx={}
    for level,(nr,nobs) in enumerate(cfg['refinements']):
        ref=None
        for i,t in enumerate(cfg['phases']):
            meta=next(x for x in rec if x['N']==cfg['N'] and x['lambda_value']==cfg['strength'] and x['phase']==t)
            parent=np.load(args.input/f"state-{cfg['N']}-{cfg['strength']}-{i}.npz")
            cap=PointCap(parent,meta)
            cap.parent_field=parent['field'][-1]
            pars=([cfg['shapes'][i]+z for z in cfg['spacers']] if level==0 else [idx[i]])
            best=np.inf
            for par in pars:
                try:
                    V,T,geom=cap.physical(par,nr)
                    print("POINT_POLE_GEOMETRY",i,par,json.dumps(geom),flush=True)
                    chart,G,UV,Fi,ell=intrinsic_harmonic(V,T,cap.N,nobs)
                    print("INTRINSIC_HARMONIC",i,par,json.dumps(chart),flush=True)
                    if G is None: raise ValueError('nonpositive canonical chart')
                    if i==0 and (ref is None or level>0): ref=G
                    if ref is None: raise ValueError("canonical initial tensor unavailable at this resolution")
                    cost=relative(G,ref)
                    res=dict(level=level,phase=i,parameters=par,price=cost,geometry=geom,chart=chart)
                    geometry_score=max(0.,-geom['minimum_section_speed'],-geom['minimum_curvature_measure_of_unsplit_core'])
                    score=1000*geometry_score+cost['rms_log']
                    if score<best:
                        best=score;idx[i]=par
                        if i==0: ref=G
                        np.savez_compressed(args.out/f'cap-{level}-{i}.npz',V=V,T=T,G=G,intrinsic_F=Fi,intrinsic_edge_lengths=ell,UV=UV,parameters=par,
                                            area_target=geom['goal'],spacer=geom['spacer'])
                except (ArithmeticError,ValueError,RuntimeError) as exc:
                    res=dict(level=level,phase=i,parameters=par,failed=str(exc))
                out.append(res)
                print('WHOLE_POINT_POLE_CAP',json.dumps(res),flush=True)
                (args.out/'summary.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':
    main()
