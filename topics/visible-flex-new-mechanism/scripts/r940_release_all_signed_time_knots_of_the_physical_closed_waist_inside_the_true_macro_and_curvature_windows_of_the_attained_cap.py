"""Vary the physical waist angle independently at each material time and propagate its true derivative across the cap."""
from pathlib import Path
from fractions import Fraction
from copy import copy
import numpy as np
from scipy.linalg import solve_triangular
from r940_reduce_every_opposite_signed_cap_and_cylinder_contact_of_the_moving_waist_to_two_continuous_planar_distances import WaistContacts
from r940_extend_the_attained_changed_closed_waist_harmonically_across_the_entire_five_step_cap_and_repair_the_true_three_dimensional_world import (
    DiskWorld,DiskAudit,Extension,TurningWaist,TIMES,TAU,bank,at,tensor,Points,restore,Paths,block)
from r940_install_a_frame_compatible_terminal_turning_profile_with_no_loss_of_either_material_waist_witness_on_the_whole_attained_cap import add_angle
class StagedTurn:
    def __init__(self,rim,c):
        self.rim=rim;self.c=np.asarray(c);self.fields={}
        if np.any(self.c[0]):raise ValueError('changed initial material boundary')
    def field(self,t):
        t=float(t)
        if t not in self.fields:
            v=at(t,self.c)/t if t else 0.*self.c[0]
            self.fields[t]=TurningWaist(self.rim,v)
        return self.fields[t]
    def position(self,u,t):return self.field(t).position(u,t)
    def frames(self,u,t):return self.field(t).frames(u,t)
class Column(TurningWaist):
    def __init__(self,field,index):
        super().__init__(field.rim,np.eye(len(field.c[0]))[index])
        self.field=field
    def terms(self,u,t):
        g=self.rim.rim(u,t);theta=np.angle(-1j*g[:,1]);basis,b1,*_=add_angle(theta,self.c)
        actual=at(t,self.field.c);angle,a1,*_=add_angle(theta,actual);b=(g[:,2]/g[:,1]).imag
        tang=np.exp(1j*angle)*g[:,1];acc=np.exp(1j*angle)*(g[:,2]+1j*a1*b*g[:,1])
        return 1j*basis*tang,1j*basis*acc+1j*b1*b*tang
    def velocity(self,u,t):return self.terms(u,t)[0]
    def frames(self,u,t):
        k=(float(t),u.tobytes())
        if k not in self.frame_values:
            p=self.position(u,t);v,a=self.terms(u,t);six=block(np.stack((p,v,a),axis=1));self.frame_values[k]=(0.*six,six)
        return self.frame_values[k]
def make_fields(base,rim,c,m,independent=False):
    turn=StagedTurn(rim,c);ext=Extension(base,rim,c[-1],m);ext.turn=turn
    deriv=[]
    if independent:
        for j in range(len(c[0])):
            col=Extension(base,rim,c[-1],m);col.turn=Column(turn,j);col.grid=ext.grid;deriv.append(col)
    return ext,deriv
def energy_jac(energy,t,Sigma,deriv):
    q=energy.q;c=np.zeros((bank.M,3));E,U,X,inv,j,sc=energy.solve(t,c)
    wa=solve_triangular(energy.l0,U.T,lower=True).T
    left=solve_triangular(energy.l0,E,lower=True);A=solve_triangular(energy.l0,left.T,lower=True).T-np.eye(10)
    err=A[energy.ij]*energy.factor;Q=q.p;y,v=bank.inverse(Q.y,Q.v,at(t,energy.W.F.mc))
    _,_,J,_=bank.map2(y,v,at(t,energy.W.F.mc));w=Points(energy.W.F.W.p,y,TAU*v).w
    dn=np.stack((w[0],TAU*w[1]),axis=1);dm=np.stack((Q.p.w[0],TAU*Q.p.w[1]),axis=1)
    tr=np.linalg.inv(J).swapaxes(-1,-2)*dn[:,None,:]/dm[:,:,None]
    tangent=np.stack([tr@f.delta(t,y,v,Sigma)[:,1:3] for f in deriv],axis=-1)
    out=np.zeros((len(err),len(deriv)));a,b=energy.ij
    for weight,d,ix in zip(q.weights,q.d,q.ix):
        grad=wa[q.cell].swapaxes(-1,-2)@d;up=grad@inv[ix];aa=inv[ix]@X[ix];vel=up@X[ix]
        gg=np.einsum('nki,nki->nk',grad[:,a],up[:,b])
        stress=gg[:,:,None,None]*aa[:,None]-up[:,a,:,None]*vel[:,b,None,:]-up[:,b,:,None]*vel[:,a,None,:]
        stress*=((weight*j[ix])[:,None]*sc[ix])[:,None,:,None];stress*=energy.factor[None,:,None,None]
        out+=np.einsum('nrab,nabc->rc',stress,tangent[ix])
    return err,out
def price_jets(z,inv,D):
    G,_,n,k,V=tensor(z);T=z[:,1:3];iG=np.linalg.inv(G);E,P=np.linalg.eigh(inv@G@inv.swapaxes(-1,-2));e=inv.swapaxes(-1,-2)@P
    gram=[];focal=[]
    for j in range(2):
        v=e[:,:,j];dT=np.einsum('ni,nijk->njk',v,D[:,1:3]);vel=np.einsum('ni,nij->nj',v,T);gram.append(2*np.einsum('nj,njk->nk',vel,dT))
        v=V[:,:,j];vx,vy=v.T;vv=np.stack((vx*vx,2*vx*vy,vy*vy),axis=1)
        vel=np.einsum('ni,nij->nj',v,T);dT=np.einsum('ni,nijk->njk',v,D[:,1:3]);h=np.einsum('ni,nij->nj',vv,z[:,3:])
        be=(iG@T@h[:,:,None])[:,:,0]
        dn=np.einsum('nj,nijk->nik',n,D[:,1:3]);ddh=np.einsum('ni,nijk->njk',vv,D[:,3:])
        focal.append(bank.RNEW*(np.einsum('nj,njk->nk',n,ddh)-np.einsum('ni,nik->nk',be,dn)-2*k[:,j,None]*np.einsum('nj,njk->nk',vel,dT)))
    return E-1.,np.stack(gram,axis=1),bank.RNEW*k,np.stack(focal,axis=1)

def contact_jac(z,DD,r):
    from scipy.spatial import cKDTree
    G,_,n,_,_=tensor(z);X=z[:,0];dX=DD[:,0];T=z[:,1:3]
    nt=np.einsum('nj,nijk->nik',n,DD[:,1:3]);dn=-np.einsum('nji,nik->njk',T.swapaxes(-1,-2)@np.linalg.inv(G),nt)
    vals=[];jac=[];mirror=np.array([1.,1.,-1.])
    def nearest(a,b,da,db,limit,same):
        k=min(20,len(b));dist,ind=cKDTree(b).query(a,k=k)
        ii=np.repeat(np.arange(len(a)),k);jj=ind.ravel();ds=dist.ravel()
        keep=(ds>1e-10)&(ds<1.2*limit)
        if same:keep&=ii!=jj
        ix=np.flatnonzero(keep)
        if not len(ix):return
        sel=ix[np.argsort(ds[ix])[:90]];i,j=ii[sel],jj[sel]
        x=(a[i]-b[j])/ds[sel,None]
        vals.extend((1.-ds[sel]/limit).tolist());jac.extend((-np.einsum('ni,nik->nk',x,da[i]-db[j])/limit).tolist())
    for sign in (-1.,1.):
        a=X+sign*r*n;da=dX+sign*r*dn
        for m,same in ((np.ones(3),True),(mirror,False)):
            nearest(a,X*m,da,dX*m[None,:,None],r,same)
    b=X-r*n;db=dX-r*dn
    for m,same in ((np.ones(3),True),(mirror,False)):
        nearest(X+r*n,b*m,dX+r*dn,db*m[None,:,None],2*r,same)
    return np.array(vals),np.array(jac).reshape(-1,DD.shape[-1])
def initial_radial_radius(root,scale):
    """A directed disk about the half-turn center contained in the actual initial waist."""
    import hashlib
    import numpy as np
    from flint import arb
    from r940_enclose_the_two_true_curvature_radius_endpoints_of_a_material_turning_profile_on_the_changed_closed_equal_speed_waist import ar,bounds,out
    file=next(root.rglob('frozen-closed-polynomial-cap-and-mass.npz'))
    if hashlib.sha256(file.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':
        raise ValueError('wrong actual Fourier waist')
    q=np.load(file);m=q['horizontal_modes'];entries=q['H'][0,0]
    if np.any(m%2!=1) or np.any(entries.imag):raise ValueError('the real centered odd-mode class is required')
    c={1:arb(1)}
    for k,v in zip(m,entries.real):c[int(k)]=c.get(int(k),arb(0))+ar(float(v))
    d={}
    for j,x in c.items():
        for k,y in c.items():
            if j>=k:d[j-k]=d.get(j-k,arb(0))+x*y
    # Half turn and reflection reduce the absolute-square radius to a cosine series on a quadrant.
    n=512;bottom=None
    for i in range(n):
        th=arb.pi()*bounds(ar(i),ar(i+1))/(2*n)
        b=d[0]+2*sum((v*(k*th).cos() for k,v in d.items() if k),arb(0))
        b=b.lower()
        if bottom is None or b<bottom:bottom=b
    if not bottom>0:raise ArithmeticError('initial centered squared radius not bounded away from zero')
    short_axis=abs(sum((((-1)**((k-1)%4//2))*v for k,v in c.items()),arb(0)))
    vmax=scale*sum((abs(k)*abs(v) for k,v in c.items()),arb(0))
    return out(scale*bottom.sqrt())[0],out(scale*short_axis)[1],out(vmax)[1]

def signed_angular_data(root,aux,rim,c):
    from flint import arb,ctx
    from r940_enclose_the_two_true_curvature_radius_endpoints_of_a_material_turning_profile_on_the_changed_closed_equal_speed_waist import terminal_box,initial_lower,ar,bounds,two_versions,out
    from math import comb
    ctx.prec=136;arc=np.load(next(root.rglob('true-015-material-waist-angular-brackets.npz')));P=bounds(*map(ar,arc['P']));scale=two_versions(rim.p.scale[0],2*arb.pi()/P)
    rf,_=terminal_box(rim,aux,P,scale);R=ar(bank.RNEW);R0=initial_lower(root,scale,R)
    n=1536;h=arb.pi()/(2*n);d=len(c)-1;S=[arb(0) for _ in c];C=S.copy();Q=S.copy();local=[]
    for i in range(n):
        th=h*bounds(ar(i),ar(i+1));x=th.sin()**2;zz=1-x;rho=rf(th);v=(2*th).sin()
        B=[comb(d,j)*x**j*zz**(d-j) for j in range(d+1)]
        B1=[comb(d-1,j)*x**j*zz**(d-1-j) for j in range(d)]
        dp=[2*(1-2*x)*B[j]+4*x*zz*d*((B1[j-1] if j>0 else 0)-(B1[j] if j<d else 0)) for j in range(d+1)]
        for j in range(d+1):
            S[j]+=h*rho*th.sin()*v*B[j];C[j]+=h*rho*th.cos()*v*B[j];Q[j]+=h*rho*v*v*B[j]
        local.append([out(rho)[0]]+[out(v) for v in dp])
    # Inputs to the finite optimizer are outward-rounded binary numbers; certification below recomputes the inequalities in exact rationals.
    ins,axis,vmax=initial_radial_radius(root,scale);eps=ar(Fraction(1,1000000));K=((1+eps)/(1-eps)).sqrt()
    drift=out((P*scale)*(K-1)/(2*(K+1)))[1]
    return dict(initial_waist_speed_upper=vmax,initial_centered_inradius_lower=ins,initial_short_axis_upper=axis,one_foot_half_turn_error_upper=drift,
                initial_radius_lower=out(R0)[0],required_radius=out(R)[1],waist_support_cells=local,
                short_weights=[out(x) for x in S],long_weights=[out(x) for x in C],long_quadratic=[out(x)[1] for x in Q])
def confirm(c,d,budget):
    Q=Fraction.from_float;r=Q(d['required_radius']);r0=Q(d['initial_radius_lower']);rmin=None;orient=None
    for i,cc in enumerate(c):
        t=Q(float(TIMES[i]));v=list(map(Q,cc))
        for row in d['waist_support_cells']:
            upper=sum(z*Q(pair[1 if z>=0 else 0]) for z,pair in zip(v,row[1:]))
            lower=sum(z*Q(pair[0 if z>=0 else 1]) for z,pair in zip(v,row[1:]))
            g=(1-t)*r0+t*Q(row[0])-r*(1+upper);o=1+lower
            rmin=g if rmin is None else min(rmin,g);orient=o if orient is None else min(orient,o)
    v=list(map(Q,c[-1]))
    def lin(k):return sum(z*Q(q[0 if z>=0 else 1]) for z,q in zip(v,d[k]))
    marked=Fraction('0.62127229997')+lin('short_weights')-Fraction(3,10)*Fraction(budget['diameter_upper'])
    unmarked=Fraction('0.31017')+lin('long_weights')-sum(z*z*Q(w)/2 for z,w in zip(v,d['long_quadratic']))
    every_shift=marked+Q(d['initial_centered_inradius_lower'])-Q(d['initial_short_axis_upper'])
    every_clock=every_shift-Q(d['one_foot_half_turn_error_upper'])
    return dict(certified=bool(min(rmin,orient,marked,unmarked)>0),radius_margin=str(rmin),orientation=str(orient),
                every_equal_arclength_phase_marked_margin=str(every_shift),every_one_ppm_waist_clock_marked_margin=str(every_clock),
                marked_margin=str(marked),unmarked_margin=str(unmarked))

def derivative_check(W,rim,c,m,sigma,co):
    E,der=make_fields(W,rim,c,m,True);j=4;t=float(TIMES[j]);y=np.r_[.011,.063,.31,.66,.94];v=np.r_[.04,.817,.442,.66,.53]
    vec=np.array([.7,-.3,.4,.2,-.8,.66,-.51]);h=2e-6;d=0.*c;d[j]=vec
    a=make_fields(W,rim,c+h*d,m)[0].delta(t,y,v,sigma);b=make_fields(W,rim,c-h*d,m)[0].delta(t,y,v,sigma)
    analytic=sum(v0*f.delta(t,y,v,sigma) for v0,f in zip(vec,der))
    err=np.max(abs((a-b)/(2*h)-analytic)/(1+abs(analytic)))
    if err>3e-6:raise ArithmeticError(('whole new angle-column derivative',err))
    V=DiskWorld(W,co,E,sigma);Z=V.any(t,np.c_[y,v]).z
    delta=np.stack([f.delta(t,y,v,sigma) for f in der],axis=-1)
    test=WaistContacts(V,t,der,sigma,129,tensor,bank.RNEW)
    baseline,_,jac,_,_=test.price(Z,delta)
    values=[];energies=[]
    def energy_value(field):
        trial=bank.MatrixEnergy(field,11,29)
        S=trial.solve(t,np.zeros((bank.M,3)))[0]
        left=solve_triangular(trial.l0,S,lower=True);S=solve_triangular(trial.l0,left.T,lower=True).T-np.eye(10)
        return S[trial.ij]*trial.factor
    energy0,ed=energy_jac(bank.MatrixEnergy(V,11,29),t,sigma,der)
    for sign in (-1.,1.):
        vv=DiskWorld(W,co,make_fields(W,rim,c+sign*h*d,m)[0],sigma);zz=vv.any(t,np.c_[y,v]).z
        band=WaistContacts(vv,t,[],sigma,129,tensor,bank.RNEW)
        values.append(band.price(zz,np.zeros((*zz.shape,0)))[0]);energies.append(energy_value(vv))
    # A genuine support tie or contact with the clamped projection has differing one-sided slopes.
    sl=(baseline-values[0])/h;sr=(values[1]-baseline)/h
    smooth=abs(sr-sl)<2e-4*(1.+abs(sl)+abs(sr))
    if not np.any(smooth):raise ArithmeticError('no differentiable directional contact for the physical verification')
    ec=float(np.max((abs(jac@vec-(sl+sr)/2)/(1.+abs(sl)+abs(sr)))[smooth]))
    ee=float(np.max(abs((energies[1]-energies[0])/(2*h)-ed@vec)/(1.+abs(ed@vec))))
    if ec>4e-5 or ee>4e-5:raise ArithmeticError(('complete cylinder contact or boundary energy row derivative',ec,ee))
    return dict(position=float(err),cylindrical_contact=ec,complete_energy=ee)
def solve_direction(W,rim,co,c,m,sigma,P0,H,kept,directed,budget,trust):
    from scipy.optimize import linprog
    from scipy import sparse
    times=np.unique(np.r_[TIMES,np.linspace(0.,1.,13)]);n=len(c)-1;d=c.shape[1];D=n*d;N=2*D+5
    ext,cols=make_fields(W,rim,c,m,True);V=DiskWorld(W,co,ext,sigma);P=bank.Graph.__new__(bank.Graph)
    for k in ('e','i','j','L','lower','y','v'):setattr(P,k,getattr(P0,k))
    P.W=V;P.pts={};E=bank.MatrixEnergy(V,16,37);blocks=[];rhs=[]
    def add(X,b):
        if len(b):
            blocks.append(sparse.csr_matrix(X));rhs.extend(np.asarray(b,float).ravel().tolist())
    def lift(rows,t,slack,offset):
        if not len(rows):return
        rows=np.asarray(rows).reshape(-1,d);C=np.zeros((len(rows),D));k=int(np.clip(np.searchsorted(TIMES,t,'right')-1,0,n-1));a=(t-TIMES[k])/(TIMES[k+1]-TIMES[k]);center=at(t,c)
        if k:C[:,(k-1)*d:k*d]+=(1-a)*rows
        C[:,k*d:(k+1)*d]+=a*rows
        A=np.zeros((len(rows),N));A[:,:D]=C;A[:,D:2*D]=-C;A[:,2*D+slack]=-1.
        add(A,np.asarray(offset).ravel()+rows@center)
    y=np.unique(np.r_[.001,.003,.01,.02,.033,.05,.075,.12,.18,.27,.4,.54,.7,.85,.95,.982,.996,(np.arange(22)+.37)/22]);u=(np.arange(41)+.21)/41
    yy,vv=np.meshgrid(y,u,indexing='ij');mesh=np.c_[yy.ravel(),vv.ravel()]
    for t in times[1:]:
        t=float(t);p=np.vstack((mesh,np.asarray(sorted(kept.get(t,[]))).reshape(-1,2)));p=p[p[:,0]<1.]
        q=V.any(t,p);DD=np.stack([f.delta(t,p[:,0],p[:,1],sigma) for f in cols],axis=-1)
        g,J,k,K=price_jets(q.z,q.inv,DD)
        for val,mat,slack,th in ((g,J,0,0.),(k,K,1,.993)):
            val=val.ravel();mat=mat.reshape(-1,d);sel=np.unique(np.r_[np.argsort(abs(val))[-105:],np.arange(0,len(val),max(1,len(val)//48))])
            lift(mat[sel],t,slack,th-val[sel]);lift(-mat[sel],t,slack,th+val[sel])
        cur,Jac=contact_jac(q.z,DD,bank.RNEW);lift(Jac,t,2,-cur)
        cylinder=WaistContacts(V,t,cols,sigma,257,tensor,bank.RNEW)
        bound,other,jac,_,_=cylinder.price(q.z,DD)
        bad=np.argsort(bound.ravel())[-128:]
        lift(jac.reshape(-1,d)[bad],t,2,-bound.ravel()[bad])
        # Compare every actual marked edge, with the same initial reference paths at every time.
        x,v=bank.inverse(P.y,P.v,at(t,V.F.mc));p0=V.any(t,np.c_[x,v]);wp=np.stack([f.delta(t,x,v,sigma)[:,0] for f in cols],axis=-1)
        dd=p0.z[P.i,0]-p0.z[P.j,0];dist=bank.mag(dd);Dlen=np.einsum('ni,nik->nk',dd/dist[:,None],wp[P.i]-wp[P.j])
        er=dist/P.L-1;el=1-dist/P.lower
        for val,mat in ((er,Dlen/P.L[:,None]),(el,-Dlen/P.lower[:,None])):
            ids=np.argsort(val)[-105:];lift(mat[ids],t,3,-val[ids])
        e,de=energy_jac(E,t,sigma,cols);v=e/max(np.linalg.norm(e),1e-10)
        lift(np.vstack((v@de,de,-de)),t,4,np.r_[-v@e,-e,e])
        V.cache.clear()
    R=directed['required_radius'];r0=directed['initial_radius_lower'];B=np.array([v[1:] for v in directed['waist_support_cells']],float)
    rr=np.array([v[0] for v in directed['waist_support_cells']]);C=B[:,:,0];U=B[:,:,1]
    for j,t in enumerate(TIMES[1:]):
        A=np.zeros((len(B),N));b=j*d;e=b+d;A[:,b:e]=U;A[:,D+b:D+e]=-C;add(A,((1-t)*r0+t*rr)/R-1.)
        A[:,b:e]=-C;A[:,D+b:D+e]=U;add(A,np.full(len(B),.995))
    base=c[1:].ravel();I=np.eye(D);tr=np.c_[I,-I,np.zeros((D,5))]
    add(tr,base+trust);add(-tr,-base+trust)
    # This lower quadratic support for the long semiaxis stays valid for both signs.
    S=np.array(directed['short_weights']);A=np.array(directed['long_weights']);Q=np.array(directed['long_quadratic'])
    Z=np.zeros((2,N));Z[0,D-d:D]=-S[:,0];Z[0,2*D-d:2*D]=S[:,1]
    cap=.075;Z[1,D-d:D]=-A[:,0]+.5*cap*Q;Z[1,2*D-d:2*D]=A[:,1]+.5*cap*Q
    add(Z,[.62127229997-.3*float(Fraction(budget['diameter_upper']))-1e-7,.31017-1e-7])
    # The zero tensor and all geometric thresholds below use an epigraph for the actual maximum residual category.
    sol=linprog(np.r_[np.full(2*D,.000005),1.,3.,1.5,2.4,.65],A_ub=sparse.vstack(blocks),b_ub=rhs,
                bounds=[(0.,cap)]*(2*D)+[(0.,None)]*5,method='highs')
    if not sol.success:return None,dict(message=sol.message,total_rows=len(rhs))
    cc=np.vstack((0.*c[0],(sol.x[:D]-sol.x[D:2*D]).reshape(n,d)))
    return cc,dict(total_rows=len(rhs),predicted=sol.x[-5:].tolist(),objective=float(sol.fun))

def periodic_shift_envelope(D,arcs,terminal,inflation):
    """Exact all-shift minimization for the finite real path data and arclength phase nodes."""
    from scipy.spatial.distance import pdist
    n=len(arcs);s=np.r_[0.,np.cumsum(arcs)];P=s[-1];u=s[:-1]
    i,j=np.triu_indices(n,1);chord=pdist(terminal)/inflation
    along=np.minimum(u[j]-u[i],P-(u[j]-u[i]))
    constant=float(np.max(chord-along))
    ans=[]
    for sign in (1,-1):
        cuts=np.unique(np.r_[0.,P,np.mod(u[:,None]-sign*u[None,:],P).ravel()])
        best=(np.inf,0.,0);nc=0
        for a,b in zip(cuts[:-1],cuts[1:]):
            if b<=a:continue
            m=(a+b)/2;v=np.mod(m+sign*u,P);idx=np.clip(np.searchsorted(s,v,'right')-1,0,n-1)
            x=v-s[idx];nx=(idx+1)%n;h=arcs[idx]
            # Initial rim points move with +1 in the common shift in both orientation classes.
            minus=float(np.max(chord-D[idx[i],idx[j]]-x[i]-x[j]))
            plus=float(np.max(chord-D[nx[i],nx[j]]-(h[i]-x[i])-(h[j]-x[j])))
            flat=max(constant,float(np.max(chord-D[idx[i],nx[j]]-x[i]-(h[j]-x[j]))),
                     float(np.max(chord-D[nx[i],idx[j]]-(h[i]-x[i])-x[j])))
            d=float(np.clip((minus-plus)/4,(a-b)/2,(b-a)/2))
            peak=max(flat,minus-2*d,plus+2*d);nc+=1
            if peak<best[0]:best=(peak,m+d,nc)
        ans.append(dict(orientation=sign,least_worst_additive_route_defect=float(best[0]),
                        optimizing_arclength_shift=float(best[1]),phase_intervals=nc))
    # If an inverse material registration has slopes in [1/b,b], its oscillatory remainder
    # after the best shift is at most P(b-1)/(2(b+1)). Two evaluated feet spend twice that.
    drift=P*(inflation-1)/(inflation+1)
    return dict(free_initial_and_terminal_relative_metric_budget=1e-6,endpoint_pair_drift_allowance=drift,
                permitted_intrinsic_distortion=inflation,orientations=ans,
                numerical_margin_after_arbitrary_waist_clock=min(v['least_worst_additive_route_defect'] for v in ans)-drift)
def reach_route_cloud(world,speed_upper,radius=Fraction(9,50),n=96):
    """Conditional reach and point-box test with integer weights on the entire initial reflected surface."""
    from math import ceil,comb
    from scipy.spatial import cKDTree
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    step=1<<16;unit=1<<28
    # These fixed material nodes and their reflected partners are on the same complete closed surface.
    boundary=np.c_[np.zeros(n),np.arange(n)/n];pieces=[boundary]
    for j in range(22):
        rr=np.sqrt((j+.45)/22.);count=max(11,round(n*rr));pieces.append(np.c_[np.full(count,1.-rr**2),(np.arange(count)+(.21+.137*j)%1)/count])
    sample=np.vstack(pieces)
    def coords(t,points):
        parts=[]
        for j in range(0,len(points),217):parts.append(world.any(t,points[j:j+217]).z[:,0].copy())
        return np.vstack(parts)
    upper=coords(0.,sample);mid=upper[:n].copy();mid[:,2]=0.
    if np.max(abs(upper[:n,2]-upper[0,2]))>1.e-8 or upper[0,2]<=0:raise ValueError('missing centered cylindrical waist')
    cloud=np.vstack((upper,upper*[1.,1.,-1.],mid))
    term=coords(1.,boundary);X=np.rint(step*cloud).astype(np.int64);Y=np.rint(step*term).astype(np.int64)
    if np.max(abs(X))>=step*100 or np.max(abs(Y))>=step*100:raise ValueError('integer point range is unexpected')
    def rootint(q,up):
        a=np.floor(np.sqrt(q)).astype(np.int64)
        a-=a*a>q;a+=(a+1)*(a+1)<=q
        if np.any(a*a>q) or np.any((a+1)*(a+1)<=q):raise ArithmeticError('integer square root failed')
        return a+(up&(a*a<q))
    pairs=cKDTree(X/step).query_pairs(float(1.87*radius),output_type='ndarray')
    d=X[pairs[:,0]]-X[pairs[:,1]];chord=rootint(np.sum(d*d,axis=1),True)
    ii,jj=np.triu_indices(n,1)
    def best_chord(A):
        d=A[ii]-A[jj];length=rootint(np.sum(d*d,axis=1),False);m=np.argmax(length)
        return int(length[m]),(int(ii[m]),int(jj[m]))
    j0,p0=best_chord(X[:n]);jt,pt=best_chord(Y)
    # The first sixteen Taylor coefficients and a rational geometric tail dominate arcsin on [0,1).
    limit=int(Fraction(19,10)*radius*step)
    table=np.ones(limit+1,dtype=np.int64)
    coef=[Fraction(comb(2*k,k),4**k*(2*k+1)) for k in range(17)]
    for k in np.unique(np.concatenate([chord+2*d for d in (2,8,32,128,512,1024,2048)])):
        if k>limit:continue
        a=Fraction(int(k),step)/(2*radius);a2=a*a
        s=coef[-1]/(1-a2)
        for q in reversed(coef[:-1]):s=q+a2*s
        table[k]=max(1,ceil(2*radius*a*s*unit))
    # Direct adjacent arcs use the true frozen trigonometric speed bound and pi<355/113.
    h=ceil(unit*2*Fraction(355,113)*Fraction.from_float(float(speed_upper))/n)
    ids=np.arange(n);clockwise=np.abs(ids[:,None]-ids[None,:]);seam=h*np.minimum(clockwise,n-clockwise)
    rows=[]
    for err in (2,8,32,128,512,1024,2048):
        k=chord+2*err;mask=k<=limit;p=pairs[mask];w=table[k[mask]]
        if len(X)*int(np.max(w,initial=0))>=2**52:raise ArithmeticError('integer graph range exceeds exact floating point addition')
        graph=coo_matrix((np.r_[w,w],(np.r_[p[:,0],p[:,1]],np.r_[p[:,1],p[:,0]])),shape=(len(X),len(X))).tocsr()
        lengths,pred=dijkstra(graph,directed=False,indices=ids,return_predecessors=True)
        for j in range(n):
            dest=np.flatnonzero(np.isfinite(lengths[j])&(np.arange(len(X))!=j));src=pred[j,dest]
            if np.any(src<0) or lengths[j,j]!=0:raise ArithmeticError('invalid finite predecessor tree')
            paid=np.asarray(graph[src,dest]).ravel().astype(np.int64)
            if np.any(paid<=0) or np.any(lengths[j,src]+paid!=lengths[j,dest]):
                raise ArithmeticError('an initial upper distance has no verified integer route')
        D=np.minimum(lengths[:,:n],seam).astype(np.int64)
        for i in range(n):D=np.minimum(D,D[:,i,None]+D[None,i,:])
        d10=np.roll(D,-1,axis=0);d01=np.roll(D,-1,axis=1)
        twice=2*h+np.minimum(D+np.roll(d10,-1,axis=1),d10+d01);imax=np.unravel_index(np.argmax(twice),twice.shape)
        U=Fraction(int(twice[imax]),2*unit);l0=Fraction(j0-2*err,step);lt=Fraction(jt-2*err,step)
        ratio=lt/U;needed=(ratio**2-1)/(ratio**2+1)
        star=None
        for stride in (12,8,6,4,3,2,1):
            sub=ids[::stride];a=lengths[sub];finite=np.all(np.isfinite(a),axis=0)
            if not np.any(finite):continue
            maximum=np.full(len(X),np.inf);maximum[finite]=np.max(a[:,finite]+np.roll(a[:,finite],-1,axis=0),axis=0)+stride*h
            for center in np.argsort(maximum)[:12]:
                if not np.isfinite(maximum[center]):break
                bound=Fraction(int(maximum[center]),unit)
                if l0<10*radius or lt**2*999999<=bound**2*1000001:continue
                paths=[];needed_ids=set(p0)
                for j in sub:
                    point=int(center);chain=[point]
                    while point!=j:
                        point=int(pred[j,point])
                        if point<0 or len(chain)>len(X):raise ArithmeticError('the short center route did not reach its boundary foot')
                        chain.append(point)
                    paths.append(chain);needed_ids.update(chain)
                witness=dict(center_node=int(center),boundary_stride=stride,pair_diameter_upper=str(bound),
                             physical_initial_points_to_enclose=sorted(map(int,needed_ids)),routes=paths)
                if star is None or len(needed_ids)<len(star['physical_initial_points_to_enclose']):star=witness
        rows.append(dict(allowed_euclidean_position_error=str(Fraction(err,step)),initial_marked_chord_lower=str(l0),
                         terminal_marked_chord_lower=str(lt),initial_rim_distance_upper=str(U),
                         common_free_metric_epsilon_lower=str(max(needed,0)),tight_arc_pair=list(map(int,imax)),
                         exact_one_ppm_conditional_exclusion=bool(l0>=10*radius and needed>Fraction(1,1000000)),
                         used_edges=len(w),one_center_witness=star))
    return dict(conditional_initial_reach=str(radius),dyadic_point_units=step,integer_length_units=unit,
                actual_parameter_nodes=sample.tolist(),rounded_points=X.tolist(),rounded_terminal_waist=Y.tolist(),
                initial_chord_nodes=list(p0),terminal_chord_nodes=list(pt),arc_integer_upper=h,point_box_cases=rows)

def boundary_path_envelope(graph,rim,world):
    """Largest initial rim distance allowed by actual cap routes for any onto rim registration."""
    from scipy.sparse.csgraph import shortest_path
    y=np.asarray(graph.y);v=np.mod(graph.v,1.)
    edge_ids=np.flatnonzero(y==0.)
    boundary=edge_ids[np.argsort(v[edge_ids])]
    angles=TAU*v[boundary];widths=np.diff(np.r_[angles,angles[0]+TAU])
    if len(boundary)<5 or np.min(widths)<=0:raise ValueError('missing cyclic initial waist vertices')
    def arc_lengths(order):
        nodes,weights=np.polynomial.legendre.leggauss(order)
        u=angles[:,None]+widths[:,None]*(1+nodes)/2
        tangent=rim.rim(u.ravel(),0.)[:,1].reshape(u.shape)
        return (np.abs(tangent)@weights)*widths/2
    arcs=arc_lengths(31);arc_check=arc_lengths(18)
    # The actual path data are quadratures. No directed conclusion follows until upper enclosures replace them.
    n=len(y);adj=np.full((n,n),np.inf);np.fill_diagonal(adj,0.)
    np.minimum.at(adj,(graph.i,graph.j),graph.L);np.minimum.at(adj,(graph.j,graph.i),graph.L)
    following=np.roll(boundary,-1)
    np.minimum.at(adj,(boundary,following),arcs);np.minimum.at(adj,(following,boundary),arcs)
    dist,previous=shortest_path(adj,directed=False,indices=boundary,return_predecessors=True)
    D=dist[:,boundary];d10=np.roll(D,-1,axis=0);d01=np.roll(D,-1,axis=1);d11=np.roll(d10,-1,axis=1)
    h,k=arcs[:,None],arcs[None,:]
    cap=(h+k+np.minimum(D+d11,d10+d01))/2
    x=(2*h+d11-D+d10-d01)/4;yoff=(2*k+d11-D+d01-d10)/4
    if np.min(np.stack((x,h-x,yoff,k-yoff))) < -2.e-11:raise ArithmeticError('boundary arc metric inequality')
    i,j=np.unravel_index(np.argmax(cap),cap.shape);count=len(boundary)
    def path(a,b):
        first=int(boundary[a]);row=int(a);cur=int(boundary[b]);out=[cur]
        while cur!=first:
            cur=int(previous[row,cur])
            if cur<0 or len(out)>n:raise ArithmeticError('unreachable cap route')
            out.append(cur)
        return out[::-1]
    upper=float(cap[i,j]);samples=np.arange(513)/513
    terminal=world.any(1.,np.c_[np.zeros(len(samples)),samples]).z[:,0]
    from scipy.spatial.distance import pdist
    chord=float(np.max(pdist(terminal)))
    ratio=chord/upper
    z=world.any(1.,np.c_[np.zeros(len(angles)),angles/TAU]).z[:,0]
    phase=periodic_shift_envelope(D,arcs,z,np.sqrt((1+1e-6)/(1-1e-6)))
    return dict(complete_arclength_registration=phase,initial_rim_intrinsic_upper_from_quadrature_paths=upper,
                actual_terminal_rim_sampled_chord=chord,all_rim_registrations_necessary_length_ratio=ratio,
                common_free_metric_necessary_relative_error=max(0.,(ratio**2-1)/(ratio**2+1)),
                initial_induced_metric_necessary_relative_error=max(0.,ratio**2-1),
                max_arc_quadrature_difference=float(np.max(abs(arcs-arc_check))),
                worst_arc_ids=[int(i),int(j)],physical_offsets=[float(x[i,j]),float(yoff[i,j])],
                boundary_graph_ids=boundary.tolist(),arcs=arcs.tolist(),corner_upper=D.tolist(),
                maximizer_corner_routes=[path(a,b) for a in (i,(i+1)%count) for b in (j,(j+1)%count)])

def main(root,aux,out):
    import json
    W,rim,old,tab,five=restore(root,aux)
    prior=json.loads(next(aux.rglob('whole_five_step_world_with_literal_disk_extension_of_its_new_waist_and_actual_three_component_corrections.json')).read_text())
    if 'independent' not in prior:raise ValueError('only the independently measured complete physical cap can be continued')
    add=np.array(prior['coeff']);co=old+add
    if np.any(add[0]) or np.any(old[0]):raise ValueError('a different initial world requires its own diameter and metric')
    _,budget=bank.diameter_radius(W.s);coef=np.array(prior['angular_controls']);c=np.outer(TIMES,coef)
    m=prior['m'];sigma=prior['sigma'];directed=signed_angular_data(root,aux,rim,coef)
    out.mkdir(exist_ok=True);file=out/'signed_waist_angle_changes_at_every_true_time_knot_on_the_complete_attained_fifth_sphere.json'
    if len(c)!=len(TIMES) or TIMES[0]!=0. or TIMES[-1]!=1. or np.any(np.diff(TIMES)<=0.):raise ValueError('changed true time knots')
    fd=derivative_check(W,rim,c,m,sigma,co);kept={}
    for t,y,v in prior['kept']:
        if y<1.:kept.setdefault(float(t),set()).add((y,v))
    zero=np.zeros_like(co);record=dict(initial_direction_error=fd,base_angular_controls=c.tolist(),old_xyz_coefficients=add.tolist(),budget=budget,
                                      angular_cell_count=len(directed['waist_support_cells']),moment_enclosures={k:v for k,v in directed.items() if k!='waist_support_cells'},
                                      base_waist_enclosure=confirm(c,directed,budget),steps=[],trials=[],controls=c.tolist())
    stamp=lambda:file.write_text(json.dumps(record));stamp()
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    ext=make_fields(W,rim,c,m)[0]
    oldext=Extension(W,rim,coef,m)
    y=np.array([.008,.053,.16,.55,.89,.97]);v=np.array([.03,.117,.671,.804,.55,.73])
    discrepancy=max(np.max(abs(oldext.delta(float(t),y,v,sigma)-ext.delta(float(t),y,v,sigma))) for t in np.linspace(0.,1.,15))
    if discrepancy>1e-9:raise ArithmeticError(('the attained true stationary profile was not restored',discrepancy))
    V=DiskWorld(W,co,ext,sigma);P0=Paths(V,data,22)
    def audit(v,nt,nn,nu,energy_size,contacts):
        P=bank.Graph.__new__(bank.Graph)
        for k in ('e','i','j','L','lower','y','v'):setattr(P,k,getattr(P0,k))
        P.W=v;P.pts={}
        E=bank.MatrixEnergy(v,*energy_size);H=DiskAudit(v,nn,nu,.421)
        times=np.unique(np.r_[TIMES,np.linspace(0.,1.,nt),tab['time']])
        result=H.aggregate(zero,times,P,E,kept,True,contacts)
        worst=None;summary=[]
        radial=np.unique(np.r_[.0002,.001,.003,.009,.022,.051,.089,.14,.2,.31,.47,.64,.82,.93,.977,.998,(np.arange(nn)+.63)/nn])
        ys,us=np.meshgrid(radial,(np.arange(nu)+.581)/nu,indexing='ij');mesh=np.c_[ys.ravel(),us.ravel()]
        for t in times:
            t=float(t)
            extra=np.array(sorted(kept.get(t,[]))).reshape(-1,2);p=np.vstack((mesh,extra[extra[:,0]<1.]))
            zz=v.any(t,p).z;empty=np.zeros((*zz.shape,0))
            test=WaistContacts(v,t,[],sigma,2*nu+1,tensor,bank.RNEW)
            val,guaranteed,_,k,j=test.price(zz,empty)
            ix=np.unravel_index(np.argmax(val),val.shape);iy=np.unravel_index(np.argmax(guaranteed),val.shape)
            rows=[float(np.max(val)),float(np.max(guaranteed)),t,(-1,1)[ix[0]],p[ix[1]].tolist(),
                  float(np.max(val-guaranteed)),test.H,(-1,1)[iy[0]],p[iy[1]].tolist()]
            summary.append(rows)
            keep=kept.setdefault(t,set())
            for i in np.argsort(val.max(axis=0))[-6:]:keep.add(tuple(p[i]))
            if worst is None or rows[0]>worst[0]:worst=rows
            v.cache.clear()
        result['all_cylindrical_generators_at_held_cap_points']=dict(worst=worst,phases=summary)
        old=result['contact'];result['contact']=max(old,worst[0]);result['score']+=1.5*(result['contact']-old)
        return result
    cur=audit(V,19,39,109,(19,49),8);record['base_working_price']=cur
    record['initial_rim_registration']=boundary_path_envelope(P0,rim,V);stamp()
    print('WHOLE RIM PATH ENVELOPE AND ALL ARCLENGTH SHIFTS ON THE ACTUAL STORED INITIAL CAP',record['initial_rim_registration']['initial_rim_intrinsic_upper_from_quadrature_paths'],record['initial_rim_registration']['complete_arclength_registration'],flush=True)
    trust=.023
    for it in range(5):
        candidate,model=solve_direction(W,rim,co,c,m,sigma,P0,None,kept,directed,budget,trust);record['latest_model']=model;stamp()
        if candidate is None:break
        accepted=False
        for f in (1.,.5,.25,.125,.0625):
            trial=(1.-f)*c+f*candidate;proof=confirm(trial,directed,budget)
            if not proof['certified']:
                record['trials'].append(dict(index=it,factor=f,waist=proof));stamp();continue
            H=make_fields(W,rim,trial,m)[0];Y=DiskWorld(W,co,H,sigma)
            try:q=audit(Y,19,39,109,(19,49),8)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as exc:
                record['trials'].append(dict(index=it,factor=f,controls=trial.tolist(),world_error=str(exc)));stamp();continue
            row=dict(index=it,factor=f,waist=proof,controls=trial.tolist(),gram=q['gram'],focus=q['focus'],contact=q['contact'],
                     graph=q['network_peak'],energy=q['energy_peak'],score=q['score'])
            record['trials'].append(row);stamp()
            if q['score']<cur['score']-2e-6 and q['gram']<cur['gram']+.0003 and q['focus']<cur['focus']+.0003 and q['contact']<cur['contact']+.0003:
                c=trial;cur=q;V=Y;record['controls']=c.tolist();record['steps'].append(row);accepted=True;stamp()
                print('TRUE SIGNED MACRO WAIST AND WHOLE POLAR WORLD ACCEPTED AT ALL THE MATERIAL TIME KNOTS',row,flush=True);break
        trust=min(.037,trust*1.16) if accepted else .42*trust
        if trust<.001:break
    final=audit(V,37,68,203,(29,77),24);record.update(independent=final,kept=[[t,*p] for t,q in kept.items() for p in sorted(q)]);stamp()
    record['terminal_rim_registration']=(record['initial_rim_registration'] if np.array_equal(c[-1],np.array(record['base_angular_controls'])[-1]) else boundary_path_envelope(P0,rim,V))
    physical_cloud=reach_route_cloud(V,directed['initial_waist_speed_upper']);record['conditional_reach_point_cloud']=physical_cloud
    print('INITIAL REACH AND EVERY ONTO WAIST CLOCK FROM VERIFIED INTEGER PATHS THROUGH ROUNDED ACTUAL POINTS',[(r['allowed_euclidean_position_error'],r['initial_rim_distance_upper'],r['common_free_metric_epsilon_lower'],None if r['one_center_witness'] is None else len(r['one_center_witness']['physical_initial_points_to_enclose'])) for r in physical_cloud['point_box_cases']],flush=True)
    stamp()
    print('INDEPENDENT SIGNED WHOLE-TIME ANGLE CONTROL AND EVERY REAL WORLD TEST',len(record['steps']),final['gram'],final['focus'],
          final['contact'],final['network_peak'],final['energy_peak'],final['worst_focal'],flush=True)
if __name__=='__main__':main(*(Path(p) for p in __import__('sys').argv[1:4]))
