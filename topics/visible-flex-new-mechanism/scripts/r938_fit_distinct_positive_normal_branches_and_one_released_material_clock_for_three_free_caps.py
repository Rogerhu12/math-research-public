"""Jointly fit branchwise normal transport and a single meridian clock at three real caps."""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial import Chebyshev,legendre
from scipy.interpolate import BPoly,BSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre

import r938_jointly_fit_the_positive_normal_coordinates_free_Dirichlet_caps_and_real_pole_positions as free
import r938_transport_a_concentrated_periodic_density_without_truncating_its_angular_frequencies as transport

old,design,polar,pos=free.old,free.design,free.polar,free.pos
PI=np.pi


def restore_cap(path,spindle):
    # Restore the returned position itself, including its polar polynomial.
    C=polar.PhysicalDisk.__new__(polar.PhysicalDisk)
    with np.load(path,allow_pickle=False) as f:
        C.data=BPoly(f['disk_bernstein'].copy(),f['disk_radial_breaks'].copy())
        C.S,C.r=float(f['disk_S']),float(f['disk_r'])
        C.coef=f['disk_gnomonic_coefficients'].copy()
        C.v,C.P=np.cos(C.r),C.S*np.sin(C.r)
        C.op=spindle;C.n=2*(C.data.c.shape[2]-1)
        C.prior_height=float(f['pole'])
        C.deriv_coeff=[C.data(C.r,nu=i)*(-1/C.S)**i for i in range(3)]
    u=np.arange(C.n)*2*PI/C.n
    X,Dr,Du,*_=C.six(np.array([C.r]),u)[:,0]
    C.area=float(PI*np.mean(X[:,0]*Du[:,1]-X[:,1]*Du[:,0]))
    C.trace=float(2*PI*C.P*np.mean(-Dr[:,2]/C.S))
    C.frame_def=None
    if C.data.c.shape[-1]!=3 or C.r<=0 or abs(C.v-.8)>1e-12:raise ValueError('Different stored polar disk')
    return C


def direction_changes(C):
    allroots=[]
    for a,b in zip(C.clock.edges[:-1],C.clock.edges[1:],strict=True):
        z=np.cos(np.arange(7)*PI/6);x=a+(b-a)*(1+z)/2
        tab=C.clock.tables(x)
        beta=tab['S'][0]+C.L*tab['E'][0]+tab['B'][0]@C.bc+C.zeta*tab['win'][0]
        f=Chebyshev.fit(z,beta,6,domain=[-1,1])
        for v in f.deriv().roots():
            if abs(v.imag)<2e-6 and v.real>=-1-1e-8 and v.real<=1+1e-8:
                allroots.append(float(np.clip(a+(b-a)*(1+v.real)/2,a,b)))
    probes=np.unique(np.r_[0.,C.clock.edges,allroots,1.])
    probes=probes[np.r_[True,np.diff(probes)>1e-7]];probes[0]=0.;probes[-1]=1.
    deriv=C.vjet((probes[:-1]+probes[1:])/2)[1]
    turns=np.r_[0.,probes[1:-1][deriv[:-1]*deriv[1:]<0],1.]
    for l,r in zip(turns[:-1],turns[1:],strict=True):
        if abs(float(np.diff(C.vjet(np.array([l,r]))[0])[0]))<1e-8:
            raise ValueError('Unresolved slope excursion')
    return turns


def stable_rule(C,turns,eta):
    cuts=list(C.clock.edges)+list(turns)+list(np.linspace(0,1,25))
    for i,(l,r) in enumerate(zip(turns[:-1],turns[1:],strict=True)):
        vl,vr=C.vjet(np.array([l,r]))[0]
        levels=np.unique(np.r_[.0001,.001,.01,.1,.25,.5,.75,.9,.99,.999,.9999,
                                1-np.asarray(eta) if i+2==len(turns) else []])
        for t in levels:
            if 0<t<1:
                goal=vl+t*(vr-vl)
                cuts.append(brentq(lambda x:C.vjet(np.array([x]))[0][0]-goal,l,r,xtol=5e-15))
    a=np.sort(cuts);a=a[np.r_[True,np.diff(a)>4e-11]];a[0]=0.;a[-1]=1.
    return a


class Radial:
    def __init__(self,C,turns,edges,n,order):
        self.C,self.edges=C,edges
        self.z,self.w=roots_legendre(order);self.n=order
        self.x,self.wx=free.gp(edges,order)
        self.v=C.vjet(self.x)[0]
        self.R=C.clock.R;self.P=C.clock.rim
        self.target=np.log(self.R/self.P)
        self.win=self.v*(4*self.x*(1-self.x))**2
        self.bx=self.basis(self.x,n,turns)
        self.count=self.bx.shape[1]
        self.bc=C.L/C.value(self.x)[3]
        self.inv=np.linalg.inv(legendre.legvander(self.z,order-1))
        self.dx=np.diff(edges)
        self.turns=turns
        self.nfree=n

    @staticmethod
    def basis(x,n,turns):
        knots=np.r_[np.zeros(3),np.linspace(0,1,n),np.ones(3)]
        full=BSpline(knots,np.eye(n+2),3)(x)[:,1:-1]
        # A separate modest physical clock freedom on the originally failing
        # zero-slope return, in addition to global splines.
        cols=[full]
        for l,r in zip(turns[:-1],turns[1:],strict=True):
            z=np.clip((x-l)/(r-l),0,1)
            cols.append((16*z**2*(1-z)**2)[:,None])
        return np.column_stack(cols)

    def anti(self,values):
        tab=values.reshape(-1,self.n)
        C=tab@self.inv.T
        coeff=legendre.legint(C,lbnd=-1,axis=1)
        before=np.r_[0,np.cumsum(.5*self.dx*(tab@self.w))]
        def take(x):
            x=np.asarray(x);idx=np.clip(np.searchsorted(self.edges,x,'right')-1,0,len(self.dx)-1)
            z=2*(x-self.edges[idx])/self.dx[idx]-1
            return before[idx]+.5*self.dx[idx]*np.einsum('ij,ij->i',legendre.legvander(z,self.n),coeff[idx])
        def derivative(x):
            x=np.asarray(x);idx=np.clip(np.searchsorted(self.edges,x,'right')-1,0,len(self.dx)-1)
            z=2*(x-self.edges[idx])/self.dx[idx]-1
            return np.einsum('ij,ij->i',legendre.legvander(z,self.n-1),C[idx])
        take.derivative=derivative
        return take

    def new(self,c):
        g0=self.bx@c
        equation=lambda z:float(self.wx@(self.v*self.bc*np.exp(g0+z*self.win)))-self.target
        l,r=-1.,1.
        for _ in range(14):
            if equation(l)<=0<=equation(r):break
            l*=2;r*=2
        else:raise ValueError('Clock normalization lost its sign change')
        z=brentq(equation,l,r,xtol=4e-14)
        d=self.bc*np.exp(g0+z*self.win)
        pr=self.anti(self.v*d)
        p=self.R*np.exp(-pr(self.x))
        ss=self.anti(p*d)
        def read(x):
            x=np.asarray(x);v,vx,_=self.C.vjet(x)
            oldp=self.C.value(x)[3]
            dd=self.C.L/oldp*np.exp(self.basis(x,self.nfree,self.turns)@c+z*v*(4*x*(1-x))**2)
            p=self.R*np.exp(-pr(x))
            return v,vx,p,dd,ss(x)
        def derivative_check(x):
            v,vx,p,d,s=read(x)
            a=pr.derivative(x);sx=ss.derivative(x);pd=p*d
            log_error=-a+v*d
            speed_error=sx-pd
            def maximum(values):
                i=np.argmax(abs(values))
                return dict(signed_value=float(values[i]),x=float(x[i]),s=float(s[i]))
            return dict(log_p_x_plus_vd=maximum(log_error),s_x_minus_pd=maximum(speed_error),
                        normalized_p_s_plus_v=maximum(v-p*a/sx) if np.all(sx>0) else None,
                        relative_clock_speed=maximum(speed_error/pd),minimum_s_x=float(sx.min()))
        read.derivative_check=derivative_check
        return read,float(z)


def sigma_width(bd,dq):
    # bound the representation in the last half using both true endpoint
    # ranges and the terminal q field, independently of the sharp waist.
    p=bd.bound_amplitudes();qlo=1+min(dq*p[3,0],dq*p[3,1]);qhi=1+max(dq*p[3,0],dq*p[3,1])
    return qlo*min(1.,1+p[1,0])/qhi,np.max(abs(p[2]))


class Angular:
    def __init__(self,C,cap,wa,opt):
        self.C,self.cap,self.wa=C,cap,wa
        self.bd=pos.Boundary(wa,cap,opt['inverse_angles'],opt['trace_modes'])
        self.ranges=self.bd.bound_amplitudes()
        self.data=transport.ReceiverData(wa,self.bd)
        self.turns=direction_changes(C);self.vals=C.vjet(self.turns)[0]
        self.nb=len(self.vals)-1
        frac=np.array([self.data.frac(v) for v in self.vals])
        self.dq=np.diff(frac)/np.diff(self.vals)
        lo,b=sigma_width(self.bd,self.dq[-1]);dv=self.vals[-1]-self.vals[-2]
        self.vpB=cap.P/cap.S**2
        if min(lo,self.vpB)<=0:raise ValueError('Unsafe genuine last density')
        self.eta=min(.15,.30*lo*self.vpB/(abs(dv)*max(b,1e-12)))
        self.nang=opt['modes'];self.nr=2*self.nb
        self.hbounds=opt['height_range']
        self.budget=opt['shape_budget']

    def grid(self,x,a,wx):
        return Shape(self,x,a,wx)


class Shape:
    def __init__(self,G,x,a,wx):
        self.x,self.a,self.wx,self.G=np.asarray(x),np.asarray(a),np.asarray(wx),G
        self.weights=old.angle_weight(a);self.cap=G.cap;self.wa=G.wa
        self.v,self.vx,_=G.C.vjet(self.x);n=len(x);na=len(a)
        self.origin=G.wa.inverse(a)[3]
        self.origin=np.column_stack((self.origin,0*a+G.C.clock.stem))
        B=G.data.captraces(a);self.traces=B
        self.base=np.zeros((6,n,na));self.rhs=np.zeros((3,n,G.nr))
        self.lower=np.ones(G.nb)
        self.branch=np.clip(np.searchsorted(G.turns,self.x,'right')-1,0,G.nb-1)
        for i in range(G.nb):
            ids=np.flatnonzero(self.branch==i)
            dv=G.vals[i+1]-G.vals[i];dq=G.dq[i]
            q=1+dq*B[1][:,2];qa=dq*B[2][:,2];xi=a+dq*B[0][:,2]
            qrange=G.ranges[3]
            qmin=1+min(dq*qrange);qmax=1+max(dq*qrange)
            lower=1.
            w=np.clip((self.v[ids]-G.vals[i])/dv,0,1)
            for right in (False,True):
                anchor=i+int(right);source='waist' if anchor==0 else ('disk' if anchor==G.nb else 'uniform')
                tree=G.data.tree(dq,source)
                lower=min(lower,1 if tree is None else tree.minimum)
                sel=w>.5 if right else w<=.5
                if not sel.any():continue
                idx=ids[sel];sign=-1 if right else 1
                t=2*(1-w[sel] if right else w[sel])
                tab,_=G.data.half(dq,source,t[:,None],xi[None,:])
                W,Wt,J,Q,Qa,Bq=np.moveaxis(tab,-1,0)
                f=G.data.frac(G.vals[anchor])
                self.base[:,idx]=np.stack((xi-a+W,
                      sign*2*self.vx[idx,None]/dv*Wt,
                      q*J,
                      f*B[0][:,2]+sign*dv/2*(t[:,None]*(xi-a)+Bq),
                      G.vals[anchor]+f*B[1][:,2]+sign*dv/2*q*Q,
                      f*B[2][:,2]+sign*dv/2*(qa*Q+q*q*Qa)))
            lower=qmin*lower
            if i==G.nb-1:
                z=np.clip((1-w)/G.eta,0,1)
                active=(1-w)<G.eta
                h=z*(1-z)**3*(1-3*z)*active
                hp=(1-z)**2*(1-10*z+15*z*z)*active
                prim=.5*z*z*(1-z)**4*active
                c=G.eta*dv/G.vpB
                self.base[0,ids]-=(c*h)[:,None]*B[0][:,1]
                self.base[1,ids]+=(self.vx[ids]*hp/G.vpB)[:,None]*B[0][:,1]
                self.base[2,ids]-=(c*h)[:,None]*B[1][:,1]
                for j,cj in ((3,0),(4,1),(5,2)):
                    self.base[j,ids]+=(c*G.eta*dv*prim)[:,None]*B[cj][:,1]
                lower-=abs(c)*np.max(abs(G.ranges[2]))
            if lower<=0:raise ValueError('No globally positive density margin on branch')
            self.lower[i]=lower
            for hno in range(2):
                s=np.clip(2*w-hno,0,1);act=(2*w>hno)&(2*w<hno+1)
                h=s*(1-s);g=1-2*s
                # The compact primitive 48*[s(1-s)]^4 has zero derivatives
                # through order three at both ends. Its derivative is <.86.
                self.rhs[0,ids,2*i+hno]=192*h**3*g*act
                self.rhs[1,ids,2*i+hno]=192*h**2*(3*g*g-2*h)*act*2*self.vx[ids]/dv
                self.rhs[2,ids,2*i+hno]=24*dv*h**4*act
        k=2*np.arange(1,G.nang+1,dtype=float)
        self.angular=[(np.sin(a[:,None]*k+h*PI/2)*k**(h-1)).T for h in range(3)]
        self.er=np.column_stack((np.cos(a),np.sin(a),0*a));self.et=np.column_stack((-np.sin(a),np.cos(a),0*a))
        self.ez=np.array([0.,0.,1.]);self.uB=a+B[0][:,0]
        self.target=G.cap.jets(self.uB,0.)
        self.densrange=G.ranges

    def chart(self,z):
        G=self.G;raw=z.reshape(G.nb,2,G.nang)
        factor=1/(1+.86*np.sum(abs(raw),axis=(1,2))/(.95*self.lower))
        c=(raw*factor[:,None,None]).reshape(G.nr,G.nang)
        A,Ax,j,P,Y,Ya=self.base
        D,Dx,I=self.rhs;S,S1,S2=self.angular
        A=A+D@c@S;Ax=Ax+Dx@c@S;j=j+D@c@S1
        P=P+I@c@S;Y=Y+I@c@S1;Ya=Ya+I@c@S2
        if np.any(j<=0) or np.any(abs(Y)>=1):raise ValueError('Positive transport evaluation failed')
        return A,Ax,j,P,Y,Ya

    def scan(self,z,clock,H=None):
        A,Ax,j,P,Y,Ya=self.chart(z)
        v,vx,p,d,s=clock(self.x);r=np.sqrt((1-Y)*(1+Y));phi=v[:,None]*A-P
        co,sn=np.cos(phi),np.sin(phi);L=r*co+Ya*sn/r;M=-r*sn+Ya*co/r
        Z=L*Ax-j*j*vx[:,None]*sn/r;T=Z/d[:,None]+M
        E1=r/j;E2=Ya/(r*j);F1=-Ax*r/j;F2=vx[:,None]*j/r-Ax*Ya/(r*j)
        normE=E1*E1+E2*E2;normF=(F1*F1+F2*F2)/d[:,None]**2;cross=(E1*F1+E2*F2)/d[:,None]
        op=np.sqrt(.5*(normE+normF+np.hypot(normE-normF,2*cross)))/p[:,None]
        bt=-Y[...,None]*self.er+r[...,None]*self.ez
        e=co[...,None]*self.et+sn[...,None]*bt
        f=-sn[...,None]*self.et+co[...,None]*bt
        Xx=p[:,None,None]*(d[:,None,None]*f+Ax[...,None]*e)
        gap=self.origin+np.einsum('i,iaj->aj',self.wx,Xx)-self.target[0,0]
        if H is None:H=float(np.clip(self.weights@gap[:,2]/self.weights.sum(),*self.G.hbounds))
        gap[:,2]-=H
        n=(vx[:,None]*j/r*co-Ax*M/j)/(p*d)[:,None]
        ell=L/(p[:,None]*j)
        wt=self.weights;measure=self.wx*p**2*d
        moments=[self.cap.area+4*np.einsum('i,ia,a',measure,j*Y,wt),
              self.cap.area/self.cap.S**2+4*np.einsum('i,ia,a',self.wx*vx,j*Y,wt),
              self.cap.trace+4*np.einsum('i,ia,a',measure,j*Y*(n+ell),wt)]
        return dict(A=A,j=j,Y=Y,P=P,Yalpha=Ya,Ax=Ax,U=Z,M=M,T=T,op=op,normE=np.sqrt(normE)/p[:,None],
              Xx=Xx,gap=gap,H=H,s=s,x=self.x,v=v,vx=vx,p=p,d=d,moments=moments)



def projection(fields,reports):
    q=lambda f,w:np.einsum('ia,a->i',w,f.weights)/f.weights.sum()
    mm=sum(q(f,r['M']**2) for f,r in zip(fields,reports,strict=True))
    gm=sum(q(f,r['U']*r['M']) for f,r in zip(fields,reports,strict=True))
    valid=mm>1e-20
    optimum=np.divide(-gm,mm,out=np.zeros_like(mm),where=valid)
    err=np.sqrt(sum(q(f,(r['U']+optimum[:,None]*r['M'])**2) for f,r in zip(fields,reports,strict=True))/3)
    idx=np.argmax(err)
    return dict(x=fields[0].x,clock=optimum,denominator=mm,perpendicular_rms=err),dict(
          max_common_clock_irreducible_weighted_rms=float(err[idx]),x_of_max=float(fields[0].x[idx]),
          nonpositive_among_resolved=int(np.sum(optimum[valid]<=0)),resolved_stations=int(np.sum(valid)))


def results(f,r):
    def peak(a):
        i,j=np.unravel_index(np.argmax(abs(a)),a.shape)
        return dict(value=float(a[i,j]),x=float(f.x[i]),s=float(r['s'][i]),
                    u=float(f.a[j]+r['A'][i,j]),alpha=float(f.a[j]),j=float(r['j'][i,j]),
                    v=float(r['v'][i]),Y=float(r['Y'][i,j]),branch=int(f.branch[i]))
    return dict(minimum_j=float(r['j'].min()),height_absolute_max=float(abs(r['Y']).max()),
                torsion_peak=peak(r['T']),normal_operator_peak=peak(r['op']),circumferential_normal_peak=peak(r['normE']),
                H=r['H'],gap=float(np.linalg.norm(r['gap'],axis=-1).max()),moments=r['moments'],
                slope_return_selected_at=[float(x) for x in f.G.turns],
                width=f.G.eta,branch_positive_lower_before_controls=f.lower.tolist())


class Family:
    def __init__(self,rad,shapes,opt):
        self.rad=rad;self.shapes=shapes;self.opt=opt
        self.nz=shapes[0].G.nr*shapes[0].G.nang
        self.size=rad.count+len(shapes)*self.nz

    def unpack(self,y):
        return y[:self.rad.count],y[self.rad.count:].reshape(len(self.shapes),self.nz)

    def residual(self,y,saveall=False):
        c,zz=self.unpack(y);clock,root=self.rad.new(c)
        work=[f.scan(z,clock) for f,z in zip(self.shapes,zz,strict=True)]
        residual=[]
        for f,r in zip(self.shapes,work,strict=True):
            ds=r['p']*r['d']
            weight=np.sqrt(f.wx[:,None]*ds[:,None]*f.weights[None,:]/(f.wx@ds*f.weights.sum()))
            T=r['T'];skew=T/(r['p'][:,None]*r['j'])
            residual.extend([(weight*np.arcsinh(T)).ravel(),(.8*weight*np.arcsinh(skew)).ravel(),
                 (1.3*weight*np.log(np.maximum(1,r['op']/f.G.budget))).ravel(),
                 (4*np.sqrt(f.weights[:,None])*r['gap']).ravel(),
                 np.array(r['moments'])-np.array([f.wa.area,PI,2*2.56])])
            # Mid-cell cumulative position is a soft training sample. Held
            # positions below use separate radial quadrature and both true traces.
            dx=f.wx[:,None,None]*r['Xx']
            rough=f.origin+np.cumsum(dx,axis=0)-.5*dx
            spread=np.linalg.norm(rough,axis=-1)
            residual.append((weight*np.maximum(0,spread-1.245)*1.5).ravel())
        residual.extend((.018*c,.0005*y[self.rad.count:]))
        if saveall:return clock,root,work
        return np.concatenate(residual)

    def fit(self,out,doc,save):
        y=np.zeros(self.size);step=self.opt['fd_step']
        for it in range(self.opt['steps']):
            value=self.residual(y);cost=float(np.linalg.norm(value))
            columns=[]
            for i in range(len(y)):
                e=np.zeros_like(y);e[i]=step
                columns.append((self.residual(y+e)-self.residual(y-e))/(2*step))
            jac=np.column_stack(columns)
            scale=np.maximum(.02,np.linalg.norm(jac,axis=0))
            jac=jac/scale
            A=jac.T@jac+self.opt['damping']*np.eye(len(y))
            change=np.linalg.solve(A,-jac.T@value)/scale
            bound=np.r_[np.full(self.rad.count,.45),np.full(len(y)-self.rad.count,.38)]
            change/=max(1.,float(np.max(abs(change)/bound)))
            rec=dict(iteration=it,cost=cost,trials=[],minimum_scaled_sv=float(np.linalg.svd(jac,compute_uv=False)[-1]))
            doc['steps'].append(rec)
            for frac in (1.,.4,.15,.04):
                trial=y+frac*change
                try:now=float(np.linalg.norm(self.residual(trial)))
                except (ValueError,FloatingPointError) as e:rec['trials'].append([frac,str(e)]);continue
                rec['trials'].append([frac,now])
                if now<cost*(1-1e-10):
                    y=trial;rec['accepted']=frac;break
            else:rec['accepted']=0.
            p=out/f'step-{it}-common-clock-and-angular-controls.npz'
            np.savez_compressed(p,y=y,change=change,old_cost=cost)
            rec['checkpoint']=design.identity(p);save()
            if rec['accepted']==0:break
        return y


def position(G,z,clock,H,edges,opt,root,tag):
    # The integration rule resolves true turning points. The spatial function
    # itself is a local C² Hermite interpolation in physical meridian length.
    nr,nu=opt['position_rings'],opt['position_angles']
    x=np.linspace(0,1,nr)
    cuts=np.unique(np.r_[x,edges])
    q,w=free.gp(cuts,opt['position_order']);a=free.ang_grid(G.wa,opt['world_alpha'])
    fields=[];step=np.diff(cuts)
    # Use blocks so the sharp waist can be integrated at its original labels.
    for k in np.array_split(np.arange(len(q)),max(1,(len(q)+99)//100)):
        F=G.grid(q[k],a,w[k]);fields.append(F.scan(z,clock,H)['Xx'])
    F=G.grid(x,a,old.angle_weight(x));RR=F.scan(z,clock,H)
    inc=np.einsum('ij,ijak->iak',w.reshape(len(step),-1),
                         np.concatenate(fields).reshape(len(step),-1,len(a),3))
    Q=F.origin+np.concatenate((np.zeros((1,len(a),3)),np.cumsum(inc,axis=0)))
    Q=Q[np.searchsorted(cuts,x)]
    U=a[None,:]+RR['A'];ua=np.linspace(0,PI/2,nu//4+1)
    rows=[free.equal_angle(points,lab,ua) for points,lab in zip(Q,U,strict=True)]
    co=np.fft.rfft(np.array(rows),axis=1)/nu
    s=RR['s'];length=float(s[-1]);t=s/length
    if t[0]!=0 or np.min(np.diff(t))<5e-7:raise ValueError('Physical Hermite positions collided')
    h=np.diff(t);dif=np.diff(co,axis=0)/h[:,None,None]
    first=np.empty_like(co);second=np.empty_like(co)
    first[1:-1]=(dif[:-1]*h[1:,None,None]+dif[1:]*h[:-1,None,None])/(h[1:]+h[:-1])[:,None,None]
    second[1:-1]=2*np.diff(dif,axis=0)/(h[1:]+h[:-1])[:,None,None]
    second[0]=second[1];second[-1]=second[-2]
    first[0]=dif[0]-h[0]*second[0]/2;first[-1]=dif[-1]+h[-1]*second[-1]/2
    raw=BPoly.from_derivatives(t,list(np.stack((co,first,second),axis=1)))
    cm=free.Closed(raw,G.wa,G.cap,H,G.C.clock.stem,length,.25)
    fpath=root/(tag+'-closed-Cartesian-position.npz')
    np.savez_compressed(fpath,normalized_meridian_breaks=t,world_bernstein=raw.c,length=length,
        pole=H,waist_phase=G.wa.phase,width=.25,material_x=x,angular_controls=z,
        **G.cap.snapshot())
    u=(np.arange(nu)+.371)*2*PI/nu
    allx=np.unique(np.r_[0,1,(x[:-1]+x[1:])/2,x[:-1]+.243*np.diff(x),x[:-1]+.787*np.diff(x)])
    maxg=0.;minarea=np.inf;kap=0.;minsupport=np.inf;cloud=[];normals=[]
    worst=[None,None]
    for part in np.array_split(allx,max(1,(len(allx)+7)//8)):
        v,vx,p,d,ss=clock(part);jets=cm.values(ss/length,u)
        err,area,curv,N=free.read_geometry(jets,p)
        for j,hv in enumerate([err,curv]):
            ir,ia=np.unravel_index(hv.argmax(),hv.shape)
            if hv[ir,ia]>[maxg,kap][j]:
                worst[j]=[float(part[ir]),float(ss[ir]),float(u[ia])]
        maxg=max(maxg,float(err.max()));kap=max(kap,float(curv.max()))
        minarea=min(minarea,float(area.min()));minsupport=min(minsupport,float(polar.dot(jets[0],N).min()))
        i=len(part)//2;cloud.append(jets[0,i,::max(1,nu//24)]);normals.append(N[i,::max(1,nu//24)])
    seamvals=cm.values(np.array([0.,1.]),u)
    target=[old.endpoint_tables(G.wa,G.cap,'left',u,H,cm.stem),G.cap.jets(u,H)]
    seam=[[float(abs(seamvals[k,i]-target[i][h,j]).max()) for k,(h,j) in enumerate(free.TERMS)] for i in range(2)]
    u=np.arange(32)*2*PI/32;cap=G.cap
    W=cap.six(np.linspace(.001,cap.r,14),u);X=W[0].copy();X[...,2]+=H
    N=np.cross(W[1],W[2]);N/=np.linalg.norm(N,axis=-1)[...,None]
    cloud.extend((X.reshape(-1,3),np.array([[0.,0.,H]])));normals.extend((N.reshape(-1,3),np.array([[0.,0.,1.]])))
    ar,xy,k=G.wa.material(u)
    for hh in (0.,cm.stem):
        cloud.append(np.column_stack((xy,0*u+hh)));normals.append(np.column_stack((np.cos(ar),np.sin(ar),0*u)))
    X=np.concatenate(cloud);N=np.concatenate(normals)
    X=np.concatenate((X,X*[1,1,-1]));N=np.concatenate((N,N*[1,1,-1]))
    largest=0.;slack=1.;ignored=0
    for i in range(0,len(X),32):
        dx=X[None,:,:]-X[i:i+32,None,:];sq=polar.dot(dx,dx);largest=max(largest,float(sq.max()))
        ignored+=int(np.sum(sq<=1e-20))
        sl=np.where(sq>1e-20,1-.5*abs(polar.dot(dx,N[i:i+32,None,:]))/np.maximum(1e-100,sq),np.inf)
        slack=min(slack,float(sl.min()))
    capr=cap.read((np.arange(31)+.35)*cap.r/31,(np.arange(79)+.32)*2*PI/79)
    return dict(position=design.identity(fpath),seam_six_jets=seam,physical_pole=H,
           raw_terminal_gap=float(np.linalg.norm(Q[-1]-F.target[0,0]-[0.,0.,H],axis=-1).max()),
           closed_metric=max(maxg,capr['relative_Gram']),peak_actual_curvature=max(kap,float(max(k)),capr['principal_curvature_peak']),
           min_normalized_area=min(minarea,capr['normalized_area_min'],1.),
           min_support=min(minsupport,float(polar.dot(X,N).min())),worst_bridge_labels=worst,
           actual_chord_D_lower=largest**.5,quarter_ball_slack=slack,ignored_near_ordered_pairs=ignored,
           cap_read=capr)


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','axis-config','inputs','out'):parser.add_argument('--'+k,type=Path,required=True)
    o=parser.parse_args();cfg=json.loads(o.config.read_bytes());ac=json.loads(o.axis_config.read_bytes())
    opt=cfg['design'];out=o.out;out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',previous_spatial_fits=0,previous_dirichlet_solves=0,previous_axis_solves=0,
             stages=[],steps=[],result=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic
        p=out/'summary.part';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        for name,digest in cfg['inputs'].items():
            if design.identity(o.inputs/name)['sha256']!=digest:raise ValueError('Different actual input '+name)
        with np.load(o.inputs/'level-1-independent.npz',allow_pickle=False) as f:
            zold=f['controls'].copy();meridian=float(f['zeta']);tilts=f['tilt'].copy()
        waist=design.load_module(o.axis_config.parent.parent/ac['inlet_source'])
        inlet=design.Inlet(waist,ac['physical_phases'],ac['angular_arc_widths'])
        clk=design.Clock(inlet,ac['design'],ac['levels'][-1]['held_sites'])
        clk.last_real=zold.copy();clk.root_height=meridian;clk.root_rates=tilts
        C=old.Cardinal(clk,zold,ac['all_angles']['radial'],ac['all_angles']['quadrature'])
        D=[Angular(C,restore_cap(o.inputs/f'phase-{i}-one-closed-position.npz',clk.caps[i]),w,opt)
           for i,w in enumerate(inlet.waists)]
        edges=stable_rule(C,D[0].turns,[d.eta for d in D])
        rad=Radial(C,D[0].turns,edges,opt['clock_modes'],opt['clock_order'])
        wx,ww=free.gp(edges,opt['work_order'])
        work=[]
        for i,g in enumerate(D):
            work.append(g.grid(wx,free.ang_grid(g.wa,opt['work_angles']),ww))
            doc['stages'].append(dict(phase=i,transport_work_cells=len(wx),angular_tree_source_checks=g.data.source_read))
            save()
        fam=Family(rad,work,opt)
        zero=np.zeros(fam.size)
        c,z,reps=fam.residual(zero,True)
        pf,ps=projection(work,reps)
        doc['initial']=dict(shared_clock_projection=ps,fields=[results(f,r) for f,r in zip(work,reps,strict=True)])
        save()
        y=fam.fit(out,doc,save);cc,zz=fam.unpack(y)
        clock,root,wr=fam.residual(y,True)
        hx,ww=free.gp(edges,opt['held_order'])
        fpath=out/'one-new-material-clock-and-all-branch-controls.npz'
        np.savez_compressed(fpath,controls=y,clock_vector=cc,implicit_root=root,original_controls=zold,
             turns=D[0].turns,quads=edges,positive_clock_order=rad.n,old_zeta=meridian,old_rates=tilts,
             normalized_old_x=rad.x,full_new_d=clock(rad.x)[3],new_physical_s=clock(rad.x)[4],new_p=clock(rad.x)[2])
        doc['new_complete_metric_definition']=design.identity(fpath);save()
        hr=[];hrep=[]
        for k,g in enumerate(D):
            f=g.grid(hx,free.ang_grid(g.wa,opt['held_angles']),ww);H=wr[k]['H']
            r=f.scan(zz[k],clock,H);hr.append(f);hrep.append(r);rec=results(f,r)
            endpoint=g.grid(np.array([0.,1.]),f.a,np.ones(2))
            A,Ax,j,P,Y,Ya=endpoint.chart(zz[k])
            ve,vx,pp,dd,_=clock(endpoint.x);pB=pp[-1];vB=ve[-1]
            rb=np.sqrt((1-Y[-1])*(1+Y[-1]));phi=vB*A[-1]-P[-1]
            cs=np.cos(phi);sn=np.sin(phi)
            bvec=-Y[-1,:,None]*endpoint.er+rb[:,None]*endpoint.ez
            ea=cs[:,None]*endpoint.et+sn[:,None]*bvec
            fa=-sn[:,None]*endpoint.et+cs[:,None]*bvec
            Nc=rb[:,None]*endpoint.er+Y[-1,:,None]*endpoint.ez
            trace=endpoint.target;ce=trace[0,1]/g.cap.P;cf=trace[1,0]
            cn=np.cross(ce,cf);cn/=np.linalg.norm(cn,axis=-1)[:,None]
            LF=rb*cs+Ya[-1]/rb*sn;MF=-rb*sn+Ya[-1]/rb*cs
            ell=LF/(pB*j[-1]);mixed=MF/(pB*j[-1]);n=(vx[-1]*j[-1]*cs/rb-Ax[-1]*MF/j[-1])/(pB*dd[-1])
            capshape=np.stack((-polar.dot(cn,trace[0,2])/g.cap.P**2,-polar.dot(cn,trace[1,1])/g.cap.P,
                              -polar.dot(cn,trace[2,0])))
            rec['endpoint_frame_e_f_N_errors']=np.max(np.linalg.norm(np.stack((ea-ce,fa-cf,Nc-cn)),axis=-1),axis=1).tolist()
            rec['actual_disk_minus_bridge_second_form']=np.max(abs(capshape-np.stack((ell,mixed,n))),axis=1).tolist()
            rec['true_waist_j_error']=float(abs(j[0]-(1+g.wa.inverse(f.a)[1])).max())
            rec['finite_branch_source_read']=g.data.source_read
            tag=f'phase-{k}';fp=out/(tag+'-new-whole-normal-field.npz')
            np.savez_compressed(fp,**{n:r[n] for n in ('x','s','p','v','vx','d','A','Ax','j','Y','Yalpha','P','T','op','U','M','normE','gap')},
                  alpha=f.a,H=H,moments=r['moments'],controls=zz[k])
            rec['normal_field']=design.identity(fp);doc['result'].append(rec);save()
            rec['closed']=position(g,zz[k],clock,H,edges,opt,out,tag);save()
        p,info=projection(hr,hrep)
        file=out/'three-phases-signed-clock-projection.npz';np.savez_compressed(file,**p)
        doc['final_clock_projection']={**info,'file':design.identity(file)}
        u=np.array([0.,1.]);v,vx,pp,dd,ss=clock(u)
        doc['metric_ends']=dict(p=pp.tolist(),s=ss.tolist(),v=v.tolist(),v_s=(vx/(pp*dd)).tolist(),
                                terminal_target=[clk.rim,clk.rim/clk.cap_radius**2])
        # Independent integration of the frozen material clock, without changing its root.
        xx,wt=free.gp(edges,rad.n+5);v,_,pp,dd,ss=clock(xx)
        doc['held_piecewise_clock_derivative_errors']=clock.derivative_check(xx)
        doc['held_radial_log_moment_error']=float(wt@(v*dd)-rad.target)
        doc['held_meridian_length_difference']=float(wt@(pp*dd)-doc['metric_ends']['s'][-1])
        doc['status']='complete';save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
