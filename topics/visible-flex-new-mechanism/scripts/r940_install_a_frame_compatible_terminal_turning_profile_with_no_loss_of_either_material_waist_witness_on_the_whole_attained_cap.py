"""Integrate a selected equal-speed terminal turning profile into both actual caps with unchanged initial metric."""
import json,sys
from pathlib import Path
from fractions import Fraction
import numpy as np
from numpy.polynomial import Polynomial
from scipy.special import comb
from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import (
    TAU,TIMES,at,bank,raw,normalized,vector,geometry,normal_jet,outer_derivatives,rad,Points,tensor,restore,
    Spliced,Higher,HeightAudit,FullAudit,SameGraph,height_basis,blend,CommonLengths,turn_profile,scorefield)
def add_angle(u,c):
    # sin(2u)*sum c_j B_{j,d}(sin^2 u), with three literal angular derivatives.
    d=len(c)-1;p=Polynomial([0.,1.]);q=Polynomial([1.,-1.])
    C=sum((c[k]*comb(d,k)*p**k*q**(d-k) for k in range(d+1)),start=Polynomial([0.]))
    st=np.sin(2*u);cs=np.cos(2*u);y=np.sin(u)**2;yp=st;ypp=2*cs;yppp=-4*st
    V=C(y);v1=C.deriv()(y)*yp;v2=C.deriv(2)(y)*yp**2+C.deriv()(y)*ypp
    v3=C.deriv(3)(y)*yp**3+3*C.deriv(2)(y)*yp*ypp+C.deriv()(y)*yppp
    return st*V,2*cs*V+st*v1,-4*st*V+4*cs*v1+st*v2,-8*cs*V-12*st*v1+6*cs*v2+st*v3
class TurningWaist:
    def __init__(self,rim,coef,cells=224,gauss=6):
        self.rim=rim;self.c=np.asarray(coef);self.cells=cells;self.h=np.pi/cells;self.tape={};self.frame_values={}
        self.nodes,self.weights=np.polynomial.legendre.leggauss(gauss);self.nodes=(self.nodes+1.)/2;self.weights/=2
    def velocity(self,u,t):
        c=self.rim.rim(u,t);ang=add_angle(np.angle(-1j*c[:,1]),self.c)[0]
        return c[:,1]*np.expm1(1j*t*ang)
    def piece(self,lo,dy,t):
        q=lo[:,None]+dy[:,None]*self.nodes
        U=self.velocity(q.ravel(),t).reshape(q.shape)
        return dy*(U@self.weights)
    def position(self,u,t):
        if t not in self.tape:
            lo=self.h*np.arange(self.cells);q=self.piece(lo,np.full(len(lo),self.h),t)
            prefix=np.r_[0.,np.cumsum(q)];self.tape[t]=prefix-prefix[-1]/2
        k=np.floor(u/np.pi).astype(int);v=u-k*np.pi
        j=np.minimum((v/self.h).astype(int),self.cells-1);lo=j*self.h
        return np.where(k%2,-1.,1.)*(self.tape[t][j]+self.piece(lo,v-lo,t))
    def frames(self,u,t):
        key=(float(t),u.tobytes())
        if key in self.frame_values:return self.frame_values[key]
        p=self.rim.p;w=p.w;c=self.rim.rim(u,t);nt=-1j*c[:,1]/abs(c[:,1]);ang=np.angle(nt)%TAU
        v=ang+p.waist.inv(ang)
        for _ in range(4):
            m,_,_,b,_,_=geometry(w,v);v-=np.angle(m/nt)/b
        _,_,_,_,_,r0=geometry(w,v)
        _,l,ld,_,_,_=geometry(w,u);v0,a,j=(w.curve(u,k) for k in (1,2,3))
        ldd=(abs(a)**2+(v0.conj()*j).real-ld**2)/l
        h,hp,hpp=(1-t)*r0+t*rad(self.rim.terminal,ang)
        b=l/h;bp=ld/h-l*l*hp/h**3
        bpp=ldd/h-3*l*ld*hp/h**3-l**3*hpp/h**4+3*l**3*hp**2/h**5
        q,f1,f2,f3=(t*a for a in add_angle(ang,self.c))
        q1=f1*b;q2=f2*b*b+f1*bp;q3=f3*b**3+3*f2*b*bp+f1*bpp
        bn=b+q1;bnp=bp+q2;bnpp=bpp+q3
        if min(bn)<=0:raise ValueError('new integrated waist loses strict convexity')
        new=nt*np.exp(1j*q);x=c[:,0]+self.position(u,t)
        cn=np.stack((x,p.scale[0]*l*1j*new,p.scale[0]*new*(1j*ld-l*bn)),axis=1)
        g,gt=[np.stack([vector(z[:,i]) for i in range(3)],axis=1) for z in (c,cn)]
        gain=b/bn;d=(bp-gain*bnp)/bn;dd=(bpp-gain*bnpp-2*d*bnp)/bn
        n=outer_derivatives(normal_jet(new,bn,bnp),normal_jet(nt,b,bp))
        a=outer_derivatives(normal_jet(1j*new,bn,bnp),normal_jet(1j*nt,b,bp))
        A=a[0]+gain[:,None,None]*n[0];A[:,2,2]=1.
        A1=a[1]+d[:,None,None]*n[0]+gain[:,None,None]*n[1]
        A2=a[2]+dd[:,None,None]*n[0]+2*d[:,None,None]*n[1]+gain[:,None,None]*n[2]
        value=g,gt,A,A1,A2,nt,new
        if len(self.frame_values)>80:self.frame_values.clear()
        self.frame_values[key]=value
        return value
def physical_candidate(old,turn,t,y,v,w,lo,hi):
    if t==0:return old.copy()
    use=np.flatnonzero(y<hi);out=old.copy()
    if not len(use):return out
    u,ii=np.unique(TAU*v[use],return_inverse=True)
    g,gt,A,A1,A2,n0,nt=[z[ii] for z in turn.frames(u,t)]
    ws=[z[use] for z in w];X=raw(ws,old[use]);D=X[:,0]-g[:,0];Du=X[:,2]-g[:,1]
    mv=lambda m,v:(m@v[:,:,None])[:,:,0]
    Z=np.stack((gt[:,0]+mv(A,D),mv(A,X[:,1]),gt[:,1]+mv(A,Du)+mv(A1,D),
                mv(A,X[:,3]),mv(A,X[:,4])+mv(A1,X[:,1]),gt[:,2]+mv(A,X[:,5]-g[:,2])+2*mv(A1,Du)+mv(A2,D)),axis=1)
    out[use]=blend(old[use],Z,y[use],ws,lo,hi);return out

def actual_turn_data(W,rim,data):
    # Only waist-to-waist chords are needed here. This independently refines the saved two coarser normal developments.
    bd=np.asarray(data['index'],int);p=data['coord'];ee=np.asarray(data['edges'],int)
    edges=ee[np.isin(ee[:,0],bd)&np.isin(ee[:,1],bd)]
    uv=np.arctan2(p[bd,1],p[bd,0])%TAU
    cyc=np.argsort(uv);u=uv[cyc];ids={int(x):i for i,x in enumerate(bd[cyc])}
    idx=np.array([[ids[int(a)],ids[int(b)]] for a,b in edges])
    # Lengths act on the attained physical initial metric, in the original material disk.
    T=CommonLengths(W);L=bank.lengths(T,p,edges,24);alpha=[]
    s=np.linspace(0.,1.,260)
    for i in range(0,len(edges),6):
        e=edges[i:i+6];x=(1.-s[None,:,None])*p[e[:,0],None,:]+s[None,:,None]*p[e[:,1],None,:]
        r2=np.sum(x*x,axis=2)
        if r2.min()<1e-17:raise ValueError('singular material sample on polar axis')
        tx=T.tangents(np.maximum(0.,1.-r2).ravel(),(np.arctan2(x[:,:,1],x[:,:,0])/TAU).ravel())
        n=np.cross(tx[:,0],tx[:,1]);n/=bank.mag(n)[:,None];n=n.reshape(len(e),len(s),3)
        a=-1j*rim.rim(u[idx[i:i+len(e),0]],0.)[:,1];a/=abs(a)
        orientation=n[:,0,0]*a.real+n[:,0,1]*a.imag
        if min(abs(orientation))<.999999:raise ArithmeticError('initial frame handedness is not resolved')
        n*=np.sign(orientation)[:,None,None]
        ez=np.array([0.,0.,1.]);v=ez[None]-n[:,0,2,None]*n[:,0];v/=bank.mag(v)[:,None]
        for j in range(len(s)-1):
            a,b=n[:,j],n[:,j+1];rot=np.cross(a,b);dot=np.sum(a*b,axis=1)
            if min(dot)<-.995:raise ArithmeticError('initial spherical transport jump')
            step=np.cross(rot,v);v+=step+np.cross(rot,step)/(1+dot[:,None])
        z=ez[None]-n[:,-1,2,None]*n[:,-1];z/=bank.mag(z)[:,None]
        alpha.extend(np.arctan2(np.sum(n[:,-1]*np.cross(z,v),axis=1),np.sum(z*v,axis=1)))
    n=-1j*rim.rim(u,1.)[:,1];theta=abs(np.angle(n[idx[:,1]]/n[idx[:,0]]))
    alpha=np.array(alpha);res=turn_profile(W,rim,idx,theta,abs(alpha),L/bank.RNEW,u)
    return dict(waist_count=len(bd),ordered_material_angles=u.tolist(),route_indices=idx.tolist(),lengths=L.tolist(),parallel_spin=alpha.tolist(),angle=theta.tolist(),fit=res)
class WholeTurn:
    def __init__(self,W,turn,lo,hi):
        self.base=W;self.F=W.F;self.s=W.s;self.c=W.c;self.turn=turn;self.lo=lo;self.hi=hi
    def changed(self,t,q,y,v):
        from copy import copy
        if t==0.:return q
        w=Points(self.F.W.p,y,TAU*v).w
        a=copy(q);a.z=physical_candidate(q.z,self.turn,t,y,v,w,self.lo,self.hi)
        return a
    def any(self,t,xy):
        xy=np.asarray(xy);return self.changed(t,self.base.any(t,xy),xy[:,0],xy[:,1])

def physical_angle_rows(base,rim,path,held,lo,hi):
    # Differentiate the entire six-jet through the physical moving waist and spatial cutoff.
    from scipy.optimize import linprog
    full=np.asarray(path['fit']['coefficients']);d=len(full);step=1.6e-5
    trial=[np.zeros(d)]+[sign*x for x in np.eye(d)*step for sign in (-1.,1.)]
    fields=[TurningWaist(rim,x) for x in trial]
    gram=[];curv=[];g0=[];k0=[];gate=0.
    def values(z,inv):
        g,_,_,k,_=tensor(z);e=np.linalg.eigvalsh(inv@g@inv.swapaxes(-1,-2))
        return np.c_[e-1.,1.-e].ravel(),np.c_[bank.RNEW*k,-bank.RNEW*k].ravel()
    target=np.ones(d)*.001
    for t0,sites in sorted(held.items()):
        t=float(t0)
        if not t:continue
        # The same fixed point set includes previous off-grid maximizers and an independent entire depth strip.
        yy=np.array([.003,.011,.019,.036,.07,.12,.19,.3,.44,.54,.68,.81,.93]);vv=np.arange(19)/19.
        y,v=np.meshgrid(yy,vv,indexing='ij');p=np.vstack((np.c_[y.ravel(),v.ravel()],np.asarray(sorted(sites)).reshape(-1,2)))
        y,v=p.T;q=base.any(t,p);ws=Points(base.F.W.p,y,TAU*v).w
        def eval_world(turn):
            return values(physical_candidate(q.z,turn,t,y,v,ws,lo,hi),q.inv)
        g,k=values(q.z,q.inv);G=[];K=[]
        for j in range(d):
            gm,km=eval_world(fields[1+2*j]);gp,kp=eval_world(fields[2+2*j])
            G.append((gp-gm)/(2*step));K.append((kp-km)/(2*step))
        G=np.transpose(G);K=np.transpose(K)
        if abs(t-1.)<1e-14:
            h=step*target/np.linalg.norm(target)
            ga,ka=eval_world(TurningWaist(rim,h));gb,kb=eval_world(TurningWaist(rim,-h))
            gate=max(np.max(abs(.5*(ga-gb)-G@h)),np.max(abs(.5*(ka-kb)-K@h)))
        gram.append(G);curv.append(K);g0.append(g);k0.append(k)
    G=np.vstack(gram);K=np.vstack(curv);g=np.concatenate(g0);k=np.concatenate(k0)
    # Keep both true principal directions and both signs at every point.
    A=np.vstack((np.c_[G,-np.ones(len(G)),np.zeros(len(G))],np.c_[K,np.zeros(len(K)),-np.ones(len(K))]))
    rhs=np.r_[-g,.993-k];theta=np.array(path['angle']);alpha=abs(np.array(path['parallel_spin']))
    idx=np.array(path['route_indices']);uv=np.asarray(path['ordered_material_angles']);n=-1j*rim.rim(uv,1.)[:,1]
    phi=np.column_stack([add_angle(np.angle(n),x)[0] for x in np.eye(d)])
    i,j=idx.T;sign=np.where((uv[j]-uv[i])%TAU<=np.pi+2.e-13,1.,-1.)
    D=(phi[j]-phi[i])*sign[:,None]
    lim=max(1.,path['fit']['independent_budget']+.0005)*np.array(path['lengths'])/bank.RNEW
    s=np.linspace(-np.pi,np.pi,1025);radius=np.hypot(lim[:,None]/2,s);active=radius<np.pi;dc=np.cos(alpha[:,None]/2+s)
    y=np.divide(np.cos(radius),dc,out=np.zeros_like(radius),where=abs(dc)>1e-14)
    lower=np.maximum(-1.,np.max(np.where(active&(dc>1e-14),y,-np.inf),axis=1))
    upper=np.minimum(1.,np.min(np.where(active&(dc< -1e-14),y,np.inf),axis=1))
    if np.any(lower>upper+1e-10):return dict(feasible=False,reason='inconsistent signed spin lifts')
    a=2*np.arccos(np.clip(np.maximum(abs(lower),abs(upper)),-1.,1.))
    b=2*np.arccos(np.clip(np.maximum.reduce([np.zeros_like(lower),lower,-upper]),-1.,1.))
    rtheta=np.linspace(0.,TAU,4097);P=np.column_stack([add_angle(rtheta,x)[1] for x in np.eye(d)])
    rt=rim.p.scale[0]*rim.terminal.evaluate(rtheta)[2]
    Q=np.vstack((D,-D,P,-P));h=np.r_[b-theta,theta-a,rt/bank.RNEW-1.,np.full(len(rt),.9999999)]
    sol=linprog(np.r_[np.full(d,.00001),1.,3.],A_ub=np.vstack((A,np.c_[Q,np.zeros((len(Q),2))])),b_ub=np.r_[rhs,h],
                bounds=[(0.,.035)]*d+[(0.,None),(0.,None)],method='highs')
    return dict(feasible=bool(sol.success),direction_gate_absolute=float(gate),true_derivative_rows=[len(g),len(k)],
                coefficients=sol.x[:d].tolist() if sol.success else [],objective=float(sol.fun) if sol.success else None,
                model_error=float(sol.x[d]) if sol.success else None,model_focal_excess=float(sol.x[d+1]) if sol.success else None)


def boundary_arc_lengths(rim,u,degree):
    a=np.r_[u,u[0]+TAU];x,w=np.polynomial.legendre.leggauss(degree)
    arg=(a[:-1,None]+a[1:,None])/2+(a[1:,None]-a[:-1,None])*x/2
    v=abs(rim.rim(arg.ravel(),0.)[:,1]).reshape(arg.shape)
    return np.r_[0.,np.cumsum((a[1:]-a[:-1])*(v@w)/2)]
def tangent_penalty(alpha,beta,length):
    v=np.minimum(length,np.maximum(0.,(length+alpha-beta)/2))
    def cost(a,x):return np.minimum(a,x)-np.sin(a)+np.sin(np.maximum(0.,a-x))
    return cost(alpha,v)+cost(beta,length-v)
def bare_lengths(X,tau,directions):
    # Conditional only on the required reach for this actual image.
    diff=X[None]-X[:,None];low=abs(diff)/bank.RNEW
    normal=abs(np.angle(tau[None]/tau[:,None]));low=np.maximum(low,normal)
    project=(diff[:,:,None]*directions.conj()[None,None]).real/bank.RNEW
    angles=np.arccos(np.minimum(1.,abs((tau[:,None]*directions.conj()[None]).real)))
    for _ in range(6):
        p=tangent_penalty(angles[:,None,:],angles[None,:,:],low[:,:,None])
        low=np.maximum(low,np.max(project+p,axis=2))
    return bank.RNEW*low
def neighbor_tangent_test(rim,turn,path,eps,upper_graph=None,bins=28,nr=40):
    # Every direction must work at the SAME length cell and the four cut-locus derivatives use the same minimizing geodesic.
    u=np.array(path['ordered_material_angles']);idx=np.array(path['route_indices']);ii,jj=idx.T;n=len(u);r=bank.RNEW
    base=rim.rim(u,0.);old=rim.rim(u,1.);new=old.copy()
    if turn is not None:
        g,z,*_=turn.frames(u,1.);new[:,0]=z[:,0,0]+1j*z[:,0,1];new[:,1]=z[:,1,0]+1j*z[:,1,1]
    tau_a=base[:,1]/abs(base[:,1]);tau=new[:,1]/abs(new[:,1])
    axis=np.exp(1j*TAU*np.arange(nr)/nr)
    a=bare_lengths(base[:,0],tau_a,axis);b=bare_lengths(new[:,0],tau,axis)
    ar=boundary_arc_lengths(rim,u,24);coarse=boundary_arc_lengths(rim,u,12);circ=ar[-1];s=ar[:-1]
    h=((s[None]-s[:,None]+circ/2)%circ-circ/2)/r
    upper=abs(h)*r
    upper[ii,jj]=np.minimum(upper[ii,jj],path['lengths']);upper[jj,ii]=upper[ii,jj]
    if upper_graph is not None:upper=np.minimum(upper,upper_graph)
    from scipy.sparse.csgraph import shortest_path
    upper=shortest_path(upper,directed=False)
    need=np.maximum(np.sqrt(1.-eps)*a,b)
    hi=np.minimum(r*abs(h),np.sqrt(1.+eps)*upper)/r;low=need/r
    records=[];bad=0;prior=0;orientation=0;chord_delta=0.
    for p,q in idx:
        lo=low[p,q];top=hi[p,q]
        if top<lo-1e-11:
            prior+=1;continue
        g=np.linspace(lo,max(lo,top),bins+1);lm=g[:-1];up=g[1:]
        def box(i,j):
            k=np.arange(n)!=i;sgn=h[i,k];d=abs(sgn);target=need[j,k]/r
            def cap(L):return (np.cosh(L[:,None])*np.cosh(d)-np.cosh(target))/(np.sinh(L[:,None])*np.sinh(d))
            val=np.maximum(cap(lm),cap(up))
            pos=np.minimum(1.,np.min(val[:,sgn>0],axis=1));neg=np.maximum(-1.,-np.min(val[:,sgn<0],axis=1))
            return neg,pos
        pl,ph=box(p,q);ql,qh=box(q,p);wrong=np.maximum(pl-ph,ql-qh)
        ep=(tau[p]*axis.conj()).real;eq=-(tau[q]*axis.conj()).real
        ap=np.arccos(np.clip(np.maximum(pl[:,None]*ep,ph[:,None]*ep),-1.,1.))
        aq=np.arccos(np.clip(np.maximum(ql[:,None]*eq,qh[:,None]*eq),-1.,1.))
        actual=((new[q,0]-new[p,0])*axis.conj()).real/r
        gap=(actual[None]-up[:,None]+tangent_penalty(ap,aq,lm[:,None])).max(axis=1)
        ok=wrong<=1e-10
        if not np.any(ok):orientation+=1
        loss=float(np.min(np.where(ok,gap,np.inf)))
        if loss>1e-9:
            bad+=1
            if np.isfinite(loss):chord_delta=max(chord_delta,loss*r)
        records.append((int(p),int(q),float(np.min(wrong)),loss if np.isfinite(loss) else None,int(np.sum(ok&(gap<=1e-9)))))
    return dict(epsilon=eps,paths=len(idx),inconsistent_direct_comparison=prior,additional_failures=bad,
                reversed_or_empty_tangent_intervals=orientation,finite_maximum_additional_chord_excess=chord_delta,
                worst_finite_examples=sorted([e for e in records if e[3] is not None],key=lambda z:-z[3])[:9],
                angular_directions=nr,length_subintervals=bins,arc_quadrature_difference=float(max(abs(ar-coarse))),
                scope='necessary finite-tolerance hinge and chord comparisons on the actual two bodies; path lengths and angles are floating estimates')

def actual_shape_checks(rim,fit):
    c=fit['coefficients'];u=TAU*np.arange(197)/197+.001301
    a=TurningWaist(rim,c);fine=TurningWaist(rim,c,461,10);zero=TurningWaist(rim,0.*np.asarray(c))
    errs={'quadrature':0.,'zero':0.,'half_turn':0.,'waist_two_jet':0.,'frame_to_second':0.}
    for t in (0.,.319,.679,1.):
        y,z,A,A1,A2,_,_=a.frames(u,t);_,z2,*_=fine.frames(u,t);g,identity,*_=zero.frames(u,t)
        errs['quadrature']=max(errs['quadrature'],float(np.max(abs(z2-z))))
        errs['zero']=max(errs['zero'],float(np.max(abs(g-identity))))
        errs['half_turn']=max(errs['half_turn'],float(np.max(abs(a.frames(u+np.pi,t)[1]+z))))
        h=1.7e-6
        qm=a.frames(u-h,t);qp=a.frames(u+h,t)
        errs['waist_two_jet']=max(errs['waist_two_jet'],float(np.max(abs((qp[1][:,:2]-qm[1][:,:2])/(2*h)-z[:,1:]))))
        errs['frame_to_second']=max(errs['frame_to_second'],float(np.max(abs((qp[3]-qm[3])/(2*h)-A2))))
    if errs['quadrature']>5e-9 or errs['zero']>1e-8 or errs['half_turn']>1e-8 or errs['waist_two_jet']>4e-6 or errs['frame_to_second']>1e-3:
        raise ArithmeticError(('physical angle control derivative or true position integral failed',errs))
    return errs

def main(root,aux,out):
    W,rim,co,tab,s0=restore(root,aux)
    prev=json.loads(next(aux.rglob('waist_frame_of_the_changed_initial_metric_in_one_registered_global_cap_position.json')).read_text())
    if 'height_accepted' not in prev or 'independent' not in prev:
        raise ValueError('only a completely evaluated transported parent can be extended')
    lo,hi=prev['selected'];curved=Spliced(W,rim,co,lo,hi);base=curved
    held={}
    for t,y,v in prev['kept']:held.setdefault(float(t),set()).add((y,v))
    if prev['height_accepted']:base=Higher(curved,np.array(prev['height_proposed_coefficients']),prev['height_fraction'])
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    out.mkdir(exist_ok=True);target=out/'true_integrated_curvature_profile_in_the_same_attained_registered_whole_cap.json'
    info=dict(parent=prev['independent'],parent_fixed_collar=prev['selected'],parent_has_secondary_height=prev['height_accepted'])
    path=actual_turn_data(W,rim,data);info['measurements']=path;target.write_text(json.dumps(info))
    fit=path['fit'];print('ACTUAL MARKED PARALLEL ROUTES AND NEW INTEGRABLE CURVATURE PROFILE',fit,flush=True)
    if not fit.get('feasible') or not fit['independent_budget_passed']:return
    geom=actual_shape_checks(rim,fit);info['new_analytic_two_jet_checks']=geom
    print('TRUE SEMIAXES OF THE CHANGED CLOSED WAIST AND ITS DIFFERENTIATED POSITION',fit['initial_axes'],fit['new_axes'],geom,flush=True)
    full=np.array(fit['coefficients'])
    shape_directions=[full];coupled={}
    for j,(a,b) in enumerate(((.009,.49),(.025,.8))):
        row=physical_angle_rows(base,rim,path,held,a,b);coupled[str(j)]=row
        if row['feasible'] and np.linalg.norm(row['coefficients'])>1e-9:
            shape_directions.append(np.array(row['coefficients']))
    info['same_waist_controls_differentiated_through_both_caps']=coupled;target.write_text(json.dumps(info))
    opts=[(j,f,a,b) for j in range(len(shape_directions)) for f in (.25,.5,1.) for a,b in ((.003,.09),(.007,.16),(.015,.25),(.025,.39),(.009,.49),(.035,.58),(.025,.8)) if np.linalg.norm(shape_directions[j])>1e-10]
    if not opts:
        info['no_changed_boundary']=True;target.write_text(json.dumps(info));return
    times=np.unique(np.r_[TIMES,np.linspace(0.,1.,15),tab['time']])
    yu=np.unique(np.r_[0.,.0017,.003,.006,.009,.016,.025,.035,.05,.09,.16,.25,.39,.49,.54,.58,.78,.8,.94,.999,(np.arange(58)+.337)*.994/58])
    v=np.arange(83)/83.;yy,vv=np.meshgrid(yu,v,indexing='ij');vv[1::2]+=.371/83;y=yy.ravel();v=vv.ravel()
    ww=Points(W.F.W.p,y,TAU*v).w
    prices=np.zeros((len(opts),4));prices[:,3]=np.inf
    turns={(j,k):TurningWaist(rim,k*c) for j,c in enumerate(shape_directions) for k in (.25,.5,1.)}
    hinge={}
    hinge['old']=neighbor_tangent_test(rim,None,path,1e-6)
    for (j,k),turn in turns.items():hinge[str((j,k))]=neighbor_tangent_test(rim,turn,path,1e-6)
    info['finite_metric_neighbor_tangents']=hinge;target.write_text(json.dumps(info))
    print('FINITE RELATIVE METRIC WAIST TANGENT WINDOWS',[(key,r['inconsistent_direct_comparison'],r['additional_failures'],r['finite_maximum_additional_chord_excess']) for key,r in hinge.items()],flush=True)
    for t in times:
        t=float(t);q=base.any(t,np.c_[y,v])
        for i,(j,f,a,b) in enumerate(opts):
            z=physical_candidate(q.z,turns[j,f],t,y,v,ww,a,b)
            gram,curv,mirror=scorefield(z,q.inv,bank.RNEW);s=[np.max(gram),np.max(curv),np.max(gram[y<=.01]),np.min(mirror)]
            prices[i,:3]=np.maximum(prices[i,:3],s[:3]);prices[i,3]=min(prices[i,3],s[3])
        W.cache.clear();W.F.jet_cache.clear();W.F.any_cache.clear();W.F.O.fixed.clear();curved.cache.clear()
    parent=prev['independent']
    merit=prices[:,0]+3*np.maximum(0.,prices[:,1]-.993)+1.5*np.maximum(0.,-prices[:,3])
    # Keep every reasonable boundary change, then check a genuinely different complete shape.
    extra=np.array([hinge[str((j,f))]['finite_maximum_additional_chord_excess'] for j,f,a,b in opts])
    merit+=2.4*extra/bank.RNEW
    ii=int(np.argmin(merit-4e-5*np.array([f for j,f,a,b in opts])))
    j,f,a,b=opts[ii];full=shape_directions[j];T=WholeTurn(base,turns[j,f],a,b)
    d=len(full)-1
    from math import prod,factorial
    unit=sum(Fraction.from_float(float(c))*Fraction(2**(d-k+1)*factorial(d),factorial(k)*prod(2*h+3 for h in range(k,d+1))) for k,c in enumerate(full))
    info.update(all_screens=prices.tolist(),options=opts,selected=opts[ii],effective_curvature_controls=(f*full).tolist(),
                selected_macro_width_gain_per_certified_old_radius=str(Fraction.from_float(f)*unit))
    target.write_text(json.dumps(info))
    print('COMPLETE MACRO-COMPATIBLE TURNING SCREEN',opts[ii],prices[ii],flush=True)
    # The global path table below has the exact same initial immersion but a genuinely changed boundary at t>0.
    from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import Paths
    paths=Paths(curved,data,18);G=SameGraph(T,paths);A=FullAudit(curved,69,199,.271)
    if prev['height_accepted']:A=HeightAudit(base,A)
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import shortest_path
    v=int(paths.e.max())+1;weight=coo_matrix((paths.L,(paths.i,paths.j)),shape=(v,v)).tocsr()
    bound=shortest_path(weight,directed=False);bd=data['index'];cent=data['coord'][bd]
    sort=np.argsort(np.arctan2(cent[:,1],cent[:,0])%TAU);nodes=bd[sort]-1
    if np.any(nodes<0):raise ValueError('a waist vertex became the deleted pole')
    info['refined_finite_tolerance_selected_waist']=neighbor_tangent_test(rim,turns[j,f],path,1e-6,bound[np.ix_(nodes,nodes)],79,103)
    target.write_text(json.dumps(info))
    test=HeightAudit(T,A);E=bank.MatrixEnergy(T,29,75)
    times=np.unique(np.r_[TIMES,np.linspace(0.,1.,33),tab['time']])
    end=test.aggregate(np.zeros_like(co),times,G,E,held,True,22)
    info['independent']=end;info['outer_contacts_and_true_hotspots']=[[t,*p] for t,q in held.items() for p in sorted(q)]
    info['scope']='the complete physical movie defined by the changed old waist curvature, retaining the registered initial induced metric and two witnesses; all displayed geometric and spectral extrema are sampled'
    target.write_text(json.dumps(info))
    print('FULL REAL INTEGRATED TURNED WAIST AND NEW WHOLE CAP',end['gram'],end['focus'],end['contact'],end['network_peak'],end['energy_peak'],end['worst_focal'],flush=True)
if __name__=='__main__':main(*(Path(p) for p in sys.argv[1:4]))
