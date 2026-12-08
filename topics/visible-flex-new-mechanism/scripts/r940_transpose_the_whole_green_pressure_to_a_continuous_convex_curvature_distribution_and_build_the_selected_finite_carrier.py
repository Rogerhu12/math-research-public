"""Take a finite conditional-gradient step in the continuous convex transverse support class."""
import json
import sys
from pathlib import Path

import numpy as np
from broad_profile import H,R,B,eta,meridian,expansion,support_jet,jet_power,mul,const,row,lift,inverse_sqrt,RoundedReleasedDisk
from full_plate import full_ambient,move_soft_six,evaluate,ALPHA,C
from all_level_pressure import transpose
from full_plate import active_steps
from scipy.interpolate import BPoly
from scipy.optimize import linprog
from scipy.special import comb

POLYS=[]
NPOLY=24


KNOTS=np.array([0.,.13,.26,.42,.54,.68,.82,.93])
ATOMS=("old_early","old_late","ellipse","diamond4","clipped3","clipped8","clipped20")
OLD=np.where(KNOTS<.42,0,1)
EPS=.00002


def bernstein_matrix(degree,u):
    k=np.arange(degree+1)
    return comb(degree,k)[None,:]*u[:,None]**k[None,:]*(1-u[:,None])**(degree-k)[None,:]


def curvature_coefficients(c):
    n=len(c)-1
    out=[]
    for i in range(n+1):
        dr=c[i+1]-c[i] if i<n else 0
        dl=c[i]-c[i-1] if i>0 else 0
        out.append(c[i]+2*((n-i)*dr-i*dl)+4*i*(n-i)*(dr-dl))
    return np.array(out)


def polynomial_atom(n,c):
    arg=mul(n.imag,n.imag)
    u=np.clip(arg[:,0],0.,1.)
    b=BPoly(np.asarray(c)[:,None],[0.,1.])
    h,hp,hpp,hppp=[b.derivative(j)(u) for j in range(4)]
    H=lift(arg,h,hp,hpp)
    Ht=2*mul(mul(n.real,n.imag),lift(arg,hp,hpp,hppp))
    return H,mul(n,H)+1j*mul(n,Ht)


def clip_section_by_exact_curvature_prices(m):
    """World covectors are evaluated on the restored true body, without another primal solve."""
    side=m.P.reshape(-1,3)
    pre=np.vstack((side,m.base_top))
    phys=m.G[m.start:]
    raw=np.empty_like(phys)
    for j in range(3):
        unit=np.zeros_like(pre);unit[:,j]=1
        raw[:,j]=np.sum(phys*forward_tangent(pre,unit),axis=1)
    gr=raw[:len(side)].reshape(m.N.shape)
    gt=raw[len(side):-1].reshape(-1,m.na,3)
    nn=m.n
    gh=gr[:,:,0]+1j*gr[:,:,2]
    side_n=(gh*np.conj(nn)).real.copy()
    side_t=(gh*np.conj(1j*nn)).real.copy()
    top=(m.blend*(gt[:,:,0]+1j*gt[:,:,2])).sum(axis=0)
    side_n[-1]+=(top*np.conj(nn[-1])).real
    side_t[-1]+=(top*np.conj(1j*nn[-1])).real
    nlen=np.hypot(m.N[:,:,0],m.N[:,:,2])
    trans=-R*nlen*(gr[:,:,1]-m.N[:,:,1]*np.sum(gr*m.N,axis=2))
    hp=m.w[:,:,None]*side_n[None,:,:]+m.dw[:,:,None]*trans[None,:,:]
    htp=m.w[:,:,None]*side_t[None,:,:]
    num=len(KNOTS)
    oldprice=np.empty((num,len(ATOMS)))
    for k in range(len(ATOMS)):
        ht=(m.e[k]*np.conj(1j*nn)).real
        oldprice[:,k]=(hp*m.h[k]+htp*ht).sum(axis=(1,2))
    nx,nz=nn.real.ravel(),nn.imag.ravel()
    hp=hp.reshape(num,-1);htp=htp.reshape(num,-1)
    cost=np.zeros((num,NPOLY+1))
    for beg in range(0,len(nx),8192):
        sl=slice(beg,beg+8192)
        u=np.clip(nz[sl]**2,0.,1.)
        b=bernstein_matrix(NPOLY,u)
        d0=NPOLY*bernstein_matrix(NPOLY-1,u)*(2*nx[sl]*nz[sl])[:,None]
        dp=np.zeros_like(b);dp[:,1:]+=d0;dp[:,:-1]-=d0
        cost+=hp[:,sl]@b+htp[:,sl]@dp
    eye=np.eye(NPOLY+1)
    radii=np.stack([curvature_coefficients(q) for q in eye],axis=1)
    results=[]
    table=[]
    for j in range(num):
        sol=linprog(cost[j],A_ub=-radii,b_ub=np.full(NPOLY+1,-.012),
                    bounds=[(eta,eta)]+[(eta,1.)]*(NPOLY-1)+[(1,1)],method='highs')
        if not sol.success:raise ArithmeticError(('linear curvature cone',j,sol.message))
        q=np.rint(sol.x*100_000_000).astype(np.int64)
        k=curvature_coefficients(q)
        if q.min()<35000000 or q.max()>100000000 or q[0]!=35000000 or q[-1]!=100000000 or k.min()<=1000000:
            raise ArithmeticError('exact rational curvature or size gate')
        c=q/1e8
        results.append(c)
        table.append(dict(depth=float(KNOTS[j]),coefficients_numerator=q.tolist(),denominator=100000000,
                          true_radius_numerator_min=int(k.min()),poly_work=float(cost[j]@c-oldprice[j,OLD[j]])))
    full=np.column_stack((oldprice,np.zeros((num,num))))
    for j in range(num):
        for k,c in enumerate(results):
            full[j,len(ATOMS)+k]=cost[j]@c
    work=full-oldprice[np.arange(num),OLD][:,None]
    return results,work,table

def atom(n,key):
    if key>=len(ATOMS):return polynomial_atom(n,POLYS[key-len(ATOMS)])
    if key<=3:
        return support_jet(n,(.85,-.85,0.,-1.)[key])
    # The exact implicit unit section x^2+z^2+gamma*x^(2p)=1 is strictly convex.
    # Normal angle is the material variable. The limiting strip is never used in the solver.
    p=(3,8,20)[key-4]
    gamma=(1-eta**2)/eta**(2*p)
    nx,nz=n[:,0].real,n[:,0].imag
    a,b=np.abs(nx),np.abs(nz)
    lo=np.zeros(len(n));hi=np.full(len(n),eta)
    for i in range(50):
        mid=(lo+hi)/2
        z=np.sqrt(np.maximum(0.,1-mid*mid-gamma*mid**(2*p)))
        test=a*z-b*(mid+p*gamma*mid**(2*p-1))
        lo=np.where(test>0,mid,lo);hi=np.where(test<=0,mid,hi)
    x=((lo+hi)/2)*np.sign(nx)
    z=np.sqrt(np.maximum(0.,1-x*x-gamma*x**(2*p)))*np.sign(nz)
    def terms():
        return x+p*gamma*x**(2*p-1),1+p*(2*p-1)*gamma*x**(2*p-2)
    def linear(f1,f2):
        Q,D=terms()
        det=-2*(Q*nx+z*D*nz)
        return (-nx*f1-2*z*f2)/det,(-D*nz*f1+2*Q*f2)/det
    for i in range(3):
        Q,D=terms()
        dx,dz=linear(1-x*x-z*z-gamma*x**(2*p),z*nx-Q*nz)
        x+=dx;z+=dz
    Q,D=terms()
    if np.max(abs(x*x+z*z+gamma*x**(2*p)-1))>5e-13 or np.max(abs(Q*nz-z*nx))>2e-12:
        raise ArithmeticError('wrong support point')
    dx,dz=linear(np.zeros(len(n)),z*n[:,1].real-Q*n[:,1].imag)
    D2=p*(2*p-1)*(2*p-2)*gamma*x**(2*p-3)
    ddx,ddz=linear(-2*(D*dx*dx+dz*dz),
                   -D2*nz*dx*dx-2*(D*dx*n[:,1].imag-dz*n[:,1].real)-Q*n[:,3].imag+z*n[:,3].real)
    E=const(x+1j*z,len(n))
    E[:,1]=dx+1j*dz;E[:,3]=ddx+1j*ddz
    return mul(n.real,E.real)+mul(n.imag,E.imag),E


def ring_basis(t,L):
    ay,yy=meridian(t,L)
    s0=[np.asarray(expansion(yy[0]-v*L)) for v in KNOTS]
    s0.append(np.zeros_like(s0[0]))
    return ay,yy,[s0[j]-s0[j+1] for j in range(len(KNOTS))]


def fields(waist,s,t,L,mixture):
    u,ii=np.unique(s,return_inverse=True)
    z,n=waist.waist_complex(u);z=z[ii];n=n[ii]
    core=z-R*n
    hs=mul(core.real,n.real)+mul(core.imag,n.imag)
    a,y,weights=ring_basis(t,L)
    aa,yy,ap,yp=row(a),row(y),row(a[1:]),row(y[1:])
    center=mul(aa,core);ey=const(0.,len(s))
    for k in np.flatnonzero(mixture.sum(axis=0)>0):
        h,E=atom(n,k)
        val,wp,wpp,wppp=sum(w*c for w,c in zip(weights,mixture[:,k]) if c>0)
        center+=mul(lift(yy,val,wp,wpp),E)
        ey+=mul(lift(yy,wp,wpp,wppp),h)
    nh=mul(yp,n);ny=-mul(ap,hs)-mul(yp,ey)
    norm=inverse_sqrt(mul(nh.real,nh.real)+mul(nh.imag,nh.imag)+mul(ny,ny))
    nh=mul(nh,norm);ny=mul(ny,norm)
    z=center+R*nh
    W=np.stack((z.real,yy+R*ny,z.imag),axis=-1)
    N=np.column_stack((nh[:,0].real,ny[:,0].real,nh[:,0].imag))
    return W,N,n


def angular_values(n):
    # Generate the fields in material chunks; retain only their position and support values.
    e=np.empty((len(ATOMS)+len(POLYS),len(n)),complex)
    h=np.empty(e.shape)
    for begin in range(0,len(n),8192):
        sub=slice(begin,begin+8192);v=const(n[sub],len(n[sub]))
        for k in range(len(e)):
            hh,ee=atom(v,k);h[k,sub]=hh[:,0];e[k,sub]=ee[:,0]
    return h,e


def forward_tangent(V,D):
    # Exact derivative of the globally applied polynomial ambient extension at V.
    x=V[:,0]+1j*V[:,2];y=V[:,1]
    dx=D[:,0]+1j*D[:,2];dy=D[:,1]
    from full_plate import S
    w,d,_=S((abs(y)-H)/(3-H));sg=np.sign(y);dw=d*sg/(3-H)*dy
    dh=dx-C*(3*w*np.conj(x*x*dx)+dw*np.conj(x**3))
    dv=dy+ALPHA*sg*(2*w*(x*dx).real+dw*(x*x).real)
    return np.column_stack((dh.real,dv,dh.imag))


class Mesh:
    def __init__(self,path,waist,mixture):
        with np.load(path) as z:
            self.V=z['V'];self.F=z['F'];self.G=z['actual_shape_load'];self.L=float(z['L'])
            self.coeff=z['world_active_coefficients'];self.lab=z['registered_s'];self.ts=z['t']
            self.ys=z['wall_y'];self.s=z['s'];self.nt,self.na=self.lab.shape
            self.start=len(self.ys)*self.na;self.end=self.start+self.nt*self.na
            self.J=float((np.diff(z['levels'])*(2*z['coarea_left'][:,1]*z['coarea_left'][:,2]
                   +z['coarea_left'][:,1]*z['coarea_right'][:,2]+z['coarea_right'][:,1]*z['coarea_left'][:,2]
                   +2*z['coarea_right'][:,1]*z['coarea_right'][:,2])/6
                   -np.diff(z['levels'])*(z['coarea_left'][:,0]**2+z['coarea_left'][:,0]*z['coarea_right'][:,0]+z['coarea_right'][:,0]**2)/3).sum())
        self.waist=waist;self.mix=mixture.copy()
        self.first=[];self.n=[];self.N=[]
        for t,ss in zip(self.ts,self.lab):
            W,N,n=fields(waist,ss,np.full(self.na,t),self.L,mixture)
            self.first.append(W[:,0]);self.N.append(N);self.n.append(n[:,0])
        self.P=np.stack(self.first);self.N=np.stack(self.N);self.n=np.stack(self.n)
        flat=self.P.reshape(-1,3);zero=np.zeros((len(flat),6,3))
        zero[:,0]=flat
        err=abs(full_ambient(zero)[:,0]-self.V[self.start:self.end]).max()
        if err>2e-11:raise ArithmeticError(('baseline material mismatch',err))
        h,e=angular_values(self.n.ravel())
        self.h=h.reshape(-1,self.nt,self.na);self.e=e.reshape(self.h.shape)
        w=ring_basis(self.ts,self.L)[2];self.w=np.stack(w)[:,0];self.dw=np.stack(w)[:,1]
        rim=self.P[-1,:,0]+1j*self.P[-1,:,2]
        # Exact physical radii for the interior triangles of the original star plate.
        num=(len(self.V)-1-self.end)//self.na
        self.frac=np.arange(num,0,-1)/(num+1)
        self.top=self.frac[:,None]*rim
        rho=abs(self.top)
        gate=np.clip((rho-.39)/(abs(rim)[None,:]-.39),0.,1.)
        self.blend=self.frac[:,None]*gate**3*(10-15*gate+6*gate**2)
        if abs(rim).min()<=.39:raise ArithmeticError('no room for the true hard disk')
        self.base_top=np.vstack((np.column_stack((self.top.real.ravel(),np.full(self.top.size,H+self.L+R),
                                                   self.top.imag.ravel())),np.array([[0.,H+self.L+R,0.]])))

    def sample(self,dmix,tangent=False):
        dd=np.einsum('jk,jt,ktn->tn',dmix,self.dw,self.h,optimize=True)
        de=np.einsum('jk,jt,ktn->tn',dmix,self.w,self.e,optimize=True)
        N=self.N
        h=np.hypot(N[:,:,0],N[:,:,2])
        delta=np.zeros_like(N);delta[:,:,1]=-h*dd
        if tangent:
            dn=delta-N*(N*delta).sum(axis=2)[:,:,None]
        else:
            nn=N+delta
            dn=nn/np.linalg.norm(nn,axis=2)[:,:,None]-N
        W=R*dn;W[:,:,0]+=de.real;W[:,:,2]+=de.imag
        W=W.reshape(-1,3)
        top=self.blend*de[-1][None,:]
        DT=np.vstack((np.column_stack((top.real.ravel(),np.zeros(top.size),top.imag.ravel())),np.zeros(3)))
        if tangent:
            roi=forward_tangent(self.P.reshape(-1,3),W)
            cap=forward_tangent(self.base_top,DT)
            return np.vstack((np.zeros((self.start,3)),roi,cap))
        P=self.P.reshape(-1,3)+W
        F0=np.zeros((len(P)+len(DT),6,3));F0[:,0]=np.vstack((P,self.base_top+DT))
        V=np.vstack((self.V[:self.start],full_ambient(F0)[:,0]))
        # Keep every Cartesian material point within .39, including the pole.
        keep=np.linalg.norm(self.base_top[:,[0,2]],axis=1)<=.39
        if np.max(abs(V[self.end:][keep]-self.V[self.end:][keep]))>3e-13:raise ArithmeticError('exact pole disk')
        return V

    def jets(self,mix):
        rows=[]
        for tv,ss in zip(self.ts,self.lab):
            rows.append(full_ambient(fields(self.waist,ss,np.full(self.na,tv),self.L,mix)[0]))
        # The entire endplate is represented in its own genuine Cartesian chart.
        rimraw=fields(self.waist,self.lab[-1],np.ones(self.na),self.L,mix)[0]
        r=rimraw[:,0,0]+1j*rimraw[:,0,2]
        r0=self.P[-1,:,0]+1j*self.P[-1,:,2]
        tp=(self.top+self.blend*(r-r0)[None,:]).ravel()
        raw=np.zeros((len(tp)+1,6,3))
        raw[:-1,0,0]=tp.real;raw[:-1,0,2]=tp.imag;raw[:,0,1]=H+self.L+R
        raw[:,1,0]=1;raw[:,2,2]=1
        return np.stack(rows),full_ambient(raw)


def baseline_report(V,F,na):
    u,lev,left,right,rep=evaluate(V,F,na)
    return rep['exact_PL_positive_price'],u,lev,left,right,rep


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=Path(sys.argv[2]),Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    waist=RoundedReleasedDisk(root,P,cfg)
    coeff=None;selected=None;overlay=None
    for j,name in enumerate(cfg['members']):
        mix0=np.eye(len(ATOMS)+len(POLYS))[OLD]
        m=Mesh(next(root.rglob(name)),waist,mix0)
        if j==0:
            sections,work,certificate=clip_section_by_exact_curvature_prices(m)
            POLYS.extend(sections)
            np.savez_compressed(out/'integer-curvature-and-true-physical-pressure-design.npz',
                                polynomials=np.stack(POLYS),all_work=work,certificates=json.dumps(certificate))
            mix0=np.eye(len(ATOMS)+len(POLYS))[OLD]
            m.mix=mix0
            hv,ev=angular_values(m.n.ravel())
            m.h=hv.reshape(-1,m.nt,m.na);m.e=ev.reshape(m.h.shape)
            coeff=np.eye(len(ATOMS)+len(POLYS))[work.argmin(axis=1)]-mix0
            slope=float(np.sum(work*coeff))
            independent=float(np.sum(m.G*m.sample(coeff,True)))
            if abs(independent-slope)>3e-9*max(1,abs(slope)):raise ArithmeticError(('dual/forward full chain',slope,independent))
            print('ACTUAL_COMPLETE_ANNULAR_CONDITIONAL_GRADIENT',json.dumps(dict(work=work.tolist(),slope=slope,base=m.J,
                   chosen_atoms=(coeff+mix0).argmax(axis=1).tolist())),flush=True)
        else:
            slope=float(np.sum(m.G*m.sample(coeff,True)))
        if slope>=0:raise ArithmeticError(('inconsistent true directional work',slope))
        efforts=list(cfg['factors']) if j==0 else [selected]
        if j==0:
            efforts.extend([.04,.01,.0025])
        trials=[];best=np.inf
        for trial_index,step in enumerate(efforts):
            if j==0 and trial_index>=len(cfg['factors']) and best<m.J:
                break
            V=m.sample(coeff*step)
            rel=m.F[(m.F>=m.end-m.na).all(axis=1)]
            # Embedded star chart of the retained top triangles must keep its original orientation.
            tri=V[rel][:,:,[0,2]];e1=tri[:,1]-tri[:,0];e2=tri[:,2]-tri[:,0]
            det=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]
            if np.any(det>=0) and np.any(det<=0):
                trials.append(dict(step=step,top_fold=int(np.sum(np.sign(det)!=np.sign(np.median(det))))));continue
            val,u,levels,left,right,rep=baseline_report(V,m.F,m.na)
            trials.append(dict(step=step,positive=val,raw=rep['exact_PL_raw_price'],residual=rep['linear_residual']))
            print('ACTUAL_FULL_FINITE_CURVATURE_DISTRIBUTION',j,json.dumps(trials[-1]),flush=True)
            if (j==0 and (selected is None or val<best)) or j==1:
                best=val;selected=step
                np.savez_compressed(out/f'new-curvature-distribution-whole-physical-mesh-{j}.npz',
                       V=V,F=m.F,green=u,levels=levels,coarea_left=left,coarea_right=right,step=step,coeff=coeff,knots=KNOTS,
                       material_s=m.s,ring_material_s=m.lab,t=m.ts,wall_y=m.ys,root=m.L)
        if selected is None or not np.isfinite(best) or best>=m.J:raise ArithmeticError(('no common physical descent',j,m.J,trials))
        W,top=m.jets(mix0+selected*coeff)
        new=m.sample(selected*coeff)
        pos=np.vstack((W[:,:,0].reshape(-1,3),top[:,0]))
        if np.max(abs(pos-new[m.start:]))>4e-12:raise ArithmeticError('actual accepted two-jet source')
        path=out/f'new-curvature-distribution-whole-physical-mesh-{j}.npz'
        with np.load(path) as state:
            G,adj,rhs,extra=transpose(new,m.F,state['green'],state['levels'],state['coarea_left'],state['coarea_right'],m.na,best)
        bases=active_steps(new,m.L)
        overlay_load=bases@G[:,1]
        if overlay is None:overlay=-overlay_load/max(np.sum(abs(overlay_load)),1e-18)
        slope2=float(overlay_load@overlay)
        ep=cfg['physical_world_amplitude']
        W1=move_soft_six(W,m.L,overlay,ep);top1=move_soft_six(top,m.L,overlay,ep)
        exact=np.vstack((new[:m.start],W1[:,:,0].reshape(-1,3),top1[:,0]))
        proposed=new.copy();proposed[:,1]+=ep*(overlay@bases)
        if np.max(abs(exact-proposed))>3e-12:raise ArithmeticError('soft polar chart mismatch')
        combined,uu,lev,ll,rr,rep=baseline_report(proposed,m.F,m.na)
        if combined>=best or slope2>=0:raise ArithmeticError(('polar response',combined,best,slope2))
        np.savez_compressed(out/f'curvature-distribution-plus-complete-polar-correction-{j}.npz',
                    V=proposed,F=m.F,green=uu,levels=lev,coarea_left=ll,coarea_right=rr,
                    full_load_before_world_step=G,adjoint_before_world_step=adj,overlay=overlay,
                    polar_six=top1,side_six=W1,world_amplitude=ep)
        np.savez_compressed(out/f'accepted-global-support-function-and-both-Cartesian-charts-{j}.npz',
                    side_six=W,polar_six=top,lower_reflection=np.array([1.,-1.,1.]),mixture=mix0+selected*coeff,knots=KNOTS,
                    actual_work=slope)
        result=dict(grid=j,base=m.J,selected=selected,best=best,combined=combined,world_slope=slope2,work=slope,trials=trials,atoms=ATOMS)
        (out/f'full-world-curvature-allocation-results-{j}.json').write_text(json.dumps(result,indent=2)+'\n')
        print('ACCEPTED_PHYSICAL_GLOBAL_CURVATURE_ALLOCATION',json.dumps(result),flush=True)

if __name__=='__main__':
    main()
