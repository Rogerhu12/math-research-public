"""Actual tilted R940C rings, with one common center integral and consistent finite second jets."""
import numpy as np
from scipy.interpolate import BPoly
from scipy.integrate import solve_ivp
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference,L,UPPER
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def S5(z):
    x=np.clip(z,0.,1.)
    return x**3*(10+x*(-15+6*x)),30*x**2*(1-x)**2


class Curves:
    @measured('C_true_exact_meridian_and_shared_finite_cap_curves_for_the_new_tilt_branch')
    def __init__(self,n):
        self.nodes={};self.geometric={}
        for k,a,b,extra in (('upper-flat',1.13,UPPER,[1.14,1.28]),('upper',0.,1.,[.25,.75]),('tube',0.,L,[])):
            nodes=np.unique(np.r_[np.linspace(a,b,n+1),extra]);Y=reference(k,nodes,np.zeros_like(nodes))
            values=Y[:,[0,1,3]][:,:,[0,2]]
            self.geometric[k]=BPoly.from_derivatives(nodes,values,extrapolate=False)
            self.nodes[k]=nodes


class Bent:
    @measured('C_real_progressive_tilt_and_both_spatial_center_coordinates_over_the_complete_new_meridian')
    def __init__(self,curves,eta,stop,sign=1.):
        self.curves=curves;self.eta=eta;self.stop=stop;self.sign=sign;self.spl={};self.diagnostics=[]
        state=np.array([0.,0.,1.24]);self.terminal=None
        for k in ('upper-flat','upper','tube'):
            geom=curves.geometric[k];nodes=curves.nodes[k]
            edge0,edge1=(nodes[-1],nodes[0]) if k=='upper' else (nodes[0],nodes[-1])
            if k=='tube':nodes=np.unique(np.r_[nodes,stop,max(0.,stop-.65)])
            def rate(t):
                radius,height=geom(t).T;rt,zt=geom(t,nu=1).T;rtt,ztt=geom(t,nu=2).T
                T=np.sqrt(zt*zt+eta*(rt*rt+zt*zt))
                # Rationalized to avoid subtracting nearly equal positive values.
                delta=eta*(rt*rt+zt*zt)/(T+abs(zt))
                dT=(zt*ztt+eta*(rt*rtt+zt*ztt))/T
                der=dT-np.sign(zt)*ztt
                if k=='upper-flat':
                    win,wp=S5((np.asarray(t)-1.14)/.14);wp=wp/.14
                elif k=='tube':
                    win,wp=S5((stop-np.asarray(t))/.65);wp=-wp/.65
                else:win,wp=1.,0.
                orient=-sign if k=='upper' else sign
                a=orient*win*delta/radius
                ap=orient*((wp*delta+win*der)/radius-win*delta*rt/radius**2)
                return a,ap,zt,ztt
            def rhs(t,y):
                a,_,zt,_=rate(t)
                return np.array([a,-zt*np.sin(y[0]),zt*np.cos(y[0])])
            ev=nodes[::-1] if k=='upper' else nodes
            sol=solve_ivp(rhs,(edge0,edge1),state,t_eval=ev,method='DOP853',rtol=3e-11,atol=3e-12,
                          max_step=(nodes[-1]-nodes[0])/32)
            if not sol.success:raise RuntimeError(sol.message)
            material=sol.y.T;state=material[-1].copy()
            if k=='upper':material=material[::-1]
            a,ap,zt,ztt=rate(nodes);theta=material[:,0];sn=np.sin(theta);cs=np.cos(theta)
            first=np.column_stack((a,-zt*sn,zt*cs))
            second=np.column_stack((ap,-ztt*sn-zt*cs*a,ztt*cs-zt*sn*a))
            self.spl[k]=BPoly.from_derivatives(nodes,np.stack((material,first,second),axis=1),extrapolate=False)
            self.diagnostics.append(dict(patch=k,terminal=state.copy(),nfev=sol.nfev,meridian_cells=len(nodes)-1))
        self.terminal=state;self.endZ=reference('tube',np.array([L]),np.array([0.]))[0,0,2]

    def six(self,k,t,p):
        t=np.asarray(t);p=np.asarray(p);Y=reference(k,t,p);x=Y[:,:,0];y=Y[:,:,1]
        if k.startswith('lower'):
            theta,cx,cz=self.terminal;cs=np.cos(theta);sn=np.sin(theta);out=Y.copy();z=Y[:,:,2].copy();z[:,0]-=self.endZ
            out[:,:,0]=x*cs-z*sn;out[:,:,2]=x*sn+z*cs
            out[:,0,0]+=cx;out[:,0,2]+=cz;return out
        tab=self.spl[k];lo,hi=tab.x[0],tab.x[-1]
        # The inherited upper-flat affine label conversion may round its final label beyond UPPER.
        # Evaluate the same endpoint polynomial and its derivatives at the original binary label.
        eps=32*np.spacing(max(1.,abs(lo),abs(hi)))
        if np.any(t<lo-eps) or np.any(t>hi+eps):
            raise ValueError(f'real {k} material label outside [{lo},{hi}]: range {t.min()} to {t.max()}')
        theta,cx,cz=tab(t,extrapolate=True).T;a,dx,dz=tab(t,nu=1,extrapolate=True).T
        ap,ddx,ddz=tab(t,nu=2,extrapolate=True).T
        c=np.cos(theta);s=np.sin(theta)
        def axis(f,df,d2f,h,dh,d2h):
            X=f[:,None]*x
            X[:,0]+=h;X[:,1]+=df*x[:,0]+dh
            X[:,3]+=2*df*x[:,1]+d2f*x[:,0]+d2h;X[:,4]+=df*x[:,2]
            return X
        xx=axis(c,-s*a,-c*a*a-s*ap,cx,dx,ddx)
        zz=axis(s,c*a,-s*a*a+c*ap,cz,dz,ddz)
        out=np.stack((xx,y,zz),axis=2)
        bad=np.flatnonzero(~np.isfinite(out).all(axis=(1,2)))
        if len(bad):raise ArithmeticError(f'nonfinite meridian field at real {k}, t={t[bad[0]]!r}, p={p[bad[0]]!r}')
        return out


def balance(world,grids):
    rows=[]
    for group in grids:
        for k,t,p,g in group:
            Y=world.six(k,t,p);T,P=Y[:,1],Y[:,2]
            rows.append(dict(patch=k,max_relative_E=np.max(abs(np.sum(T*T,axis=1)/g[:,0]-1)),
                max_relative_F=np.max(abs(np.sum(T*P,axis=1)/np.sqrt(g[:,0]*g[:,1]))),
                max_relative_G=np.max(abs(np.sum(P*P,axis=1)/g[:,1]-1))))
    return rows
