"""Material shell cuts for radial reparametrizations of an actual closed cap.

The routines act on six derivatives of a SINGLE physical immersion. Repeated
labels used for a scalar shell must be independently registered at a common
spatial radius. No inference about other Cartesian deformations is made. For the flow theorem see
results/R938-a-transverse-flow-certifies-the-entire-signed-normal-tube-of-a-closed-surface.md.
"""
import numpy as np

from r938_enforce_a_whole_sphere_diameter_by_a_physical_radial_map_and_fit_its_shape import cap,gn,old,A,M,R0,DOT,NORM

def point_data(j):
    x,t,u,tt,tu,uu=j;s=NORM(x)
    if min(s)<=0:raise ValueError('no spatial radius at the origin')
    w=x/s[:,None];normal=np.cross(u,t);area=NORM(normal)
    if min(area)<1e-9:raise ValueError('singular physical point')
    normal/=area[:,None];z=DOT(w,normal)
    g=np.stack((DOT(t,t),DOT(t,u),DOT(u,u)),axis=-1);sg=np.stack((DOT(w,t),DOT(w,u)),axis=-1)
    B=np.stack((DOT(normal,tt),DOT(normal,tu),DOT(normal,uu)),axis=-1)
    # Material vectors of two unit basis directions. For a stationary spatial
    # radius choose the input unit meridian as the first vector.
    a=w-z[:,None]*normal;h=NORM(a);fallback=h<2e-10
    a=np.where(fallback[:,None],t/NORM(t)[:,None],a/np.maximum(h[:,None],1.e-24))
    v=np.cross(normal,a)
    rhs=np.stack((np.stack((DOT(t,a),DOT(t,v)),axis=-1),np.stack((DOT(u,a),DOT(u,v)),axis=-1)),axis=-2)
    tr=np.linalg.solve(old.matrix_entries(g),rhs)
    ii=np.swapaxes(tr,-1,-2)@old.matrix_entries(B)@tr
    return dict(s=s,sg=sg,h=h,zeta=z,g=g,B=ii,stationary=fallback)

def roots_of_positive_quadratic(A,B,C):
    """Solve A x²+B x+C<=0 in long double, separately at A=0."""
    A,B,C=(np.asarray(z,np.longdouble) for z in (A,B,C))
    if np.any(A<0):raise ValueError('negative leading coefficient')
    lo=np.full(A.shape,-np.inf,np.longdouble);hi=-lo.copy();empty=np.zeros(A.shape,bool)
    zero=A==0;linear=zero&(B!=0);root=np.zeros_like(A);root[linear]=-C[linear]/B[linear]
    lo[linear&(B<0)]=root[linear&(B<0)];hi[linear&(B>0)]=root[linear&(B>0)]
    empty|=zero&(B==0)&(C>0)
    disc=B*B-4*A*C;empty|=(~zero)&(disc<0);ok=(~zero)&(~empty)
    q=-.5*(B+np.copysign(np.sqrt(np.maximum(0,disc)),B));double=ok&(q==0);lo[double]=0;hi[double]=0
    ok&=~double;u=q[ok]/A[ok];v=C[ok]/q[ok];lo[ok]=np.minimum(u,v);hi[ok]=np.maximum(u,v)
    lo[empty]=np.inf;hi[empty]=-np.inf
    return lo,hi

def metric_window(d,eps,contraction=False):
    # x=L-1, real mirror pair g+ and g-. The recurrent c² cancels exactly.
    E,F,G=np.asarray(d['g'],dtype=np.longdouble).T
    t,u=np.asarray(d['sg'],dtype=np.longdouble).T
    k=t*u;e=np.longdouble(eps)**2
    l,h=roots_of_positive_quadratic((1-e)*k*k,2*F*k-e*(E*u*u+G*t*t),F*F-e*E*G)
    l+=1;h+=1;i=int(np.argmax(l));j=int(np.argmin(h))
    lo=max(0.,float(l[i]));hi=min(1. if contraction else np.inf,float(h[j]))
    return dict(nonempty=bool(lo<=hi and hi>0),lower=lo,upper=hi,lower_site=i,upper_site=j)
def minimum_relative_shear(d,contract):
    # Return a pair of floating bounds from the full intersection. Endpoints
    # are used as diagnostics, never as directed certificates.
    left=0.;right=1.
    for _ in range(48):
        md=(left+right)/2
        if metric_window(d,md,contract)['nonempty']:right=md
        else:left=md
    return dict(last_empty=left,first_nonempty=right,window=metric_window(d,right,contract))
def curvature_window(d,psi,b,accel,r):
    """Physical Schur cut. All d entries belong to this one spatial shell."""
    s=d['s'];z=d['zeta'];h2=d['h']**2;c=psi/s;norm=np.hypot(np.sqrt(np.maximum(0,1-z*z)),c*z/b)
    cp=(b-c)/s;gamma=c*cp/b;eta=-(c/b+2)*cp
    II=d['B'];a=(c*II[:,0,0]+z*(gamma+eta*h2))/norm
    cross=c*II[:,0,1]/norm;e=(c*II[:,1,1]+z*gamma)/norm
    G1=c*c+(b*b-c*c)*h2;G2=c*c;k=1/r
    dp=z*c*h2/(norm*b)
    tang=np.abs(e)/G2
    slack_plus=k*G2+e;slack_minus=k*G2-e
    # A nearly singular Schur pivot is marked unresolved, except at a
    # strictly positive margin where both scalar tests are unambiguous.
    pivot=np.minimum(slack_plus,slack_minus);tol=1e-11*np.maximum(1.,k*G2)
    bad=pivot<-tol;undec=(np.abs(pivot)<=tol)
    den1=np.maximum(slack_plus,tol);den2=np.maximum(slack_minus,tol)
    low=-k*G1+cross**2/den1-a;high=k*G1-cross**2/den2-a
    van=dp==0
    settled=pivot>tol
    uncertain_basis=d['stationary']&(d['h']>0)
    settled&=~uncertain_basis
    undec|=uncertain_basis
    bad|=settled&van&((low>1e-10)|(high< -1e-10))
    undec|=settled&van&(np.minimum(abs(low),abs(high))<1e-10)
    bad|=settled&(low>high+tol)
    bad&=~uncertain_basis
    valid=(~van)&settled
    ll=np.full(len(s),-np.inf,np.longdouble);hh=-ll.copy()
    q1=np.asarray(low[valid],np.longdouble)/np.asarray(dp[valid],np.longdouble)
    q2=np.asarray(high[valid],np.longdouble)/np.asarray(dp[valid],np.longdouble)
    ll[valid]=np.minimum(q1,q2)
    hh[valid]=np.maximum(q1,q2)
    ia=int(ll.argmax());ib=int(hh.argmin());lo=float(ll[ia]);hi=float(hh[ib])
    # Recover physical principal curvatures without diagonalizing in a
    # distorted coordinate chart.
    tr=(a+dp*accel)/G1+e/G2;dif=(a+dp*accel)/G1-e/G2
    curvature=(abs(tr)+np.hypot(dif,2*cross/np.sqrt(G1*G2)))/2
    return dict(max_true_principal=float(curvature.max()),curvature_site=int(curvature.argmax()),
       max_true_level_tangent=float(tang.max()),level_tangent_site=int(tang.argmax()),
       failed_independently_of_acceleration=int(bad.sum()),singular_or_near_boundary=int(undec.sum()),
       acceleration_lower=lo,acceleration_upper=hi,lower_site=ia,upper_site=ib,
       nonempty_at_fixed_value_slope=bool(not bad.any() and not undec.any() and lo<=hi),
       unresolved_or_outside_base_acceleration=bool(bad.any() or undec.any() or not lo<=accel<=hi))
def base_law(s,r,m=M):
    d=5*r-R0;q=(s-R0)/d
    if q<0:raise ValueError('the hard radius law is identity in the protected ball')
    a=(1+q**m)**(-1/m);b=a**(m+1);psi=R0+d*q*a;acc=-(m+1)*q**(m-1)*a**(2*m+1)/d
    return psi,b,acc

class RegisteredShells:
    """Bisection uses X, followed by all six derivatives at the same labels."""
    def __init__(self,base,basis,coeff,C,n=96):
        from r938_enforce_a_whole_sphere_diameter_by_a_physical_radial_map_and_fit_its_shape import Correction
        d=base.free_data(np.array([A]),n);small=Correction(d)
        self.tags=small.tags;self.C=np.asarray(C,float);self.n=n;self.u=2*np.pi*np.arange(n)/n
        self.parts=[];original=cap.Ball(base,basis)
        for a,b,v,B,P in original.pieces:
            co=v.copy()
            for ax,m in enumerate(basis.modes):
                ar=coeff[basis.edges[ax]:basis.edges[ax+1]]
                nb=len(basis.use)*len(m);bulk=B@ar[:nb].reshape(len(basis.use),len(m))
                for k,z in zip(m,bulk.T,strict=True):cap.put_mode(co,ax,k,z)
                for z,(k,j) in zip(ar[nb:],gn.polar_modes(ax),strict=True):cap.put_mode(co,ax,k,P[k,j]*z)
            vals=[cap.angular(co,n,du) for du in (0,1,2)]
            cs=[]
            for dt,du in gn.JETS:
                w=vals[du];deg=len(co)-1
                q=w if dt==0 else np.diff(w,n=dt,axis=0)*(deg if dt==1 else deg*(deg-1))/(b-a)**dt
                cs.append(q)
            self.parts.append((a,b,cs))
        self.ends=np.array([a[1] for a in self.parts]);self.start=self.parts[0][0]
    def jet(self,t,ids,only_position=False):
        from r938_enforce_a_whole_sphere_diameter_by_a_physical_radial_map_and_fit_its_shape import product,ramp,bump
        t,ids=np.broadcast_arrays(t,ids);t=t.ravel();ids=ids.ravel();u=self.u[ids]
        if min(t)<A-1e-11 or max(t)>gn.TMAX+1e-11:raise ValueError('invalid original material stations')
        pt=np.clip(np.searchsorted(self.ends,t,side='right'),0,len(self.parts)-1);cnt=1 if only_position else 6
        j=np.empty((cnt,len(t),3))
        for pi in np.unique(pt):
            a,b,cs=self.parts[pi];group=pt==pi;z=(t[group]-a)/(b-a);ul=ids[group]
            for k in range(cnt):
                co=cs[k];v=cap.bval(len(co)-1,z)
                j[k,group]=np.einsum('iv,vij->ij',v,co[:,ul,:])
        if not np.any(self.C):return j
        res=j.copy();one=np.zeros((cnt,len(t)));one[0]=1
        cache={}
        for cost,(cen,width,tag,ax) in zip(self.C,self.tags,strict=True):
            if not cost:continue
            key=(cen,width,tag)
            if key not in cache:
                if cen is None:fv=ramp(t,1.26,1.52)
                else:fv=tuple(np.where(t>A,v,0.) for v in bump(t,cen,width,cen==A+.035))
                f=one.copy();f[0]=fv[0]
                if not only_position:f[1]=fv[1];f[3]=fv[2]
                if cen is None and tag in ('Xx2','Xy2'):
                    v=j[...,0 if tag=='Xx2' else 1]
                    ang=v*v if only_position else product(v,v)
                elif cen is None:ang=one
                else:
                    n=int(tag);ang=one.copy();ang[0]=np.cos(n*u)
                    if not only_position:ang[2]=-n*np.sin(n*u);ang[5]=-n*n*np.cos(n*u)
                cache[key]=f*ang if only_position else product(f,ang)
            wt=cache[key];raw=j[...,ax] if ax<2 else one
            res[...,ax]+=cost*(wt*raw if only_position else product(wt,raw))
        return res
    def prepare(self,nb):
        cuts=np.unique(np.r_[self.start,self.ends])
        self.ts=np.unique(np.concatenate([np.linspace(a,b,nb+1) for a,b in zip(cuts[:-1],cuts[1:])]))
        # Work on one independent quadrant, omitting the collapsed pole.
        self.labels=np.arange(self.n//4+1)
        self.S=NORM(self.jet(*[x.ravel() for x in np.meshgrid(self.ts,self.labels,indexing='ij')],only_position=True)[0]).reshape(len(self.ts),len(self.labels))
    def level(self,s):
        mask=(self.S[:-1]-s)*(self.S[1:]-s)<0
        ti,iu=np.nonzero(mask);a=self.ts[ti];b=self.ts[ti+1];u=self.labels[iu]
        if not len(a):return None,None
        v=self.S[ti,iu]-s
        for _ in range(49):
            t=(a+b)/2;f=NORM(self.jet(t,u,True)[0])-s
            left=f*v>0;a=np.where(left,t,a);b=np.where(left,b,t)
        t=(a+b)/2;return self.jet(t,u),np.column_stack((t,self.u[u]))

def real_number(value):
    """Display unbounded windows with a JSON label, preserving their sign."""
    value=float(value)
    if np.isfinite(value):return value
    if np.isnan(value):raise ArithmeticError('undefined real reading')
    return '+infinity' if value>0 else '-infinity'

def finite_tree(v):
    if isinstance(v,dict):return {str(k):finite_tree(z) for k,z in v.items()}
    if isinstance(v,(list,tuple)):return [finite_tree(z) for z in v]
    if isinstance(v,(float,np.floating)):return real_number(v)
    if isinstance(v,(bool,np.bool_)):return bool(v)
    if isinstance(v,np.integer):return int(v)
    return v

def flow_rows(pre,d,r):
    # Reflection in z preserves every inequality for an odd f. Include the
    # cap, its protected shoulder, the pole and a central copy of the waist.
    # On the entire straight generalized cylinder Nz=0, so its height drops out.
    pp=old.physical(pre,pre['j'],protected=True)
    def part(x,n,t,u,k):
        ids=np.meshgrid(t,u,indexing='ij')
        return (x.reshape(-1,3),n.reshape(-1,3),
                np.stack((np.full(x.shape[:-1],k),*ids),axis=-1).reshape(-1,3))
    x=d['j'][0];n=np.cross(d['j'][2],d['j'][1]);n/=NORM(n)[...,None]
    xw=pp['X'][:1].copy();xw[...,2]=0
    rows=[part(pp['X'],pp['N'],pre['t'],pre['u'],0),part(x,n,d['t'],d['u'],1),
          part(xw,pp['N'][:1],np.array([0.]),pre['u'],2),
          (d['pole'].reshape(1,3),np.array([[0.,0.,1.]]),np.array([[3.,gn.TMAX,0.]]))]
    x,n,tag=(np.concatenate(z,axis=0) for z in zip(*rows,strict=True))
    H=DOT(x[:,:2],n[:,:2])-r*DOT(n[:,:2],n[:,:2])
    w=x[:,2]-r*n[:,2];y=np.abs(w);K=n[:,2]*np.sign(w)
    return H,K,y,tag

def active_lambda(H,K,y,tag):
    a=K*y
    pos=np.flatnonzero(a>0);neg=np.flatnonzero(a<0);flat=np.flatnonzero(a==0)
    i=int(pos[np.argmax(-H[pos]/a[pos])]) if len(pos) else None
    j=int(neg[np.argmin(-H[neg]/a[neg])]) if len(neg) else None
    k=int(flat[np.argmin(H[flat])]) if len(flat) else None
    lower=max(0.,-H[i]/a[i] if i is not None else 0.)
    upper=-H[j]/a[j] if j is not None else np.inf
    def row(idx):
        return None if idx is None else dict(tag=tag[idx].tolist(),horizontal=float(H[idx]),coefficient=float(a[idx]),height=float(y[idx]))
    def worst(lam):
        score=H+lam*a;idx=int(score.argmin())
        return dict(lambda_value=float(lam),margin=float(score[idx]),site=row(idx))
    # For reporting a numerical optimum, maximize a concave polygonal
    # function on a declared compact interval. The sign test above covers all lambda>0.
    l=1.e-5;h=16.
    for _ in range(62):
        u=(2*l+h)/3;v=(l+2*h)/3
        if np.min(H+u*a)<np.min(H+v*a):l=u
        else:h=v
    choices=[worst(z) for z in (1.e-5,(h+l)/2,16.)]
    return dict(open_lower=lower,open_upper=upper,
                finite_rows_have_strict_lambda=bool(lower<upper and (k is None or H[k]>0)),
                lower_row=row(i),upper_row=row(j),flat_row=row(k),ordinary=worst(1.),
                horizontal_limit=worst(0.),best_on_1e_5_to_16=max(choices,key=lambda x:x['margin']))

class VerticalFlow:
    """Exact finite inequalities in a monotone f on the sorted actual heights.

    Work with f(y)=s0*y+g(y), 0<=g'<=M. g(0)=0. For each height first
    intersect all pointwise intervals. The least admissible majorant of their
    lower endpoints is max(cumulative lower from the left, upper-slope cones
    sent leftward from later lower endpoints). Compare it with every upper
    endpoint. This tests arbitrary height knots; it is not a fixed-knot fit.
    """
    def __init__(self,H,K,y,tag,s0=1.e-5):
        self.y,self.inv=np.unique(np.r_[0.,y],return_inverse=True)
        self.inv=self.inv[1:];self.s0=s0;self.a=H+K*s0*y;self.K=K
        self.tag=tag;self.flat=K==0;self.pos=K>0;self.neg=K<0
    def least(self,margin,M):
        K=self.K;a=self.a;inv=self.inv;s=self.y
        low=np.zeros(len(s));hi=np.full(len(s),np.inf);hi[0]=0.
        np.maximum.at(low,inv[self.pos],(margin-a[self.pos])/K[self.pos])
        np.minimum.at(hi,inv[self.neg],(margin-a[self.neg])/K[self.neg])
        g=np.maximum.accumulate(low)
        if np.isfinite(M):
            g=np.maximum(g,M*s+np.maximum.accumulate((low-M*s)[::-1])[::-1])
            # At the maximizing site the cone cancellation may have roundoff.
            g=np.maximum(g,0.)
        v=self.a+K*g[inv]
        bad=max(float((g-hi).max()),0.)
        valid=(bad<=2e-12 and np.min(v)>=margin-4e-12)
        return valid,g
    def solve(self,M):
        l=float(self.a.min())-1.e-8;h=max(2.,abs(l)+1)
        for _ in range(15):
            if not self.least(h,M)[0]:break
            h*=2
        else:raise ValueError('could not bracket finite-geometry support margin')
        for _ in range(41):
            md=(l+h)/2
            if self.least(md,M)[0]:l=md
            else:h=md
        ok,g=self.least(l,M);height=self.y;f=self.s0*height+g
        if not ok:raise ArithmeticError('lost the finite support bracket')
        v=self.a+self.K*g[self.inv];i=int(v.argmin())
        # Certificate here means the finite observed values; cell interiors
        # and smoothing of these very close height knots are not verified.
        positive=height[1:]>height[:-1]
        delta=np.diff(f)[positive]/np.diff(height)[positive]
        return dict(slope_ceiling=M+self.s0,finite_margin=float(v[i]),margin_bracket=[l,h],
                    first_worst=self.tag[i].tolist(),heights=len(height),at_origin=float(f[0]),
                    max_value=float(f.max()),sampled_secant_slope_extremes=[float(delta.min()),float(delta.max())]),f

def main():
    import argparse,json,time,traceback
    from pathlib import Path
    import r938_enforce_a_whole_sphere_diameter_by_a_physical_radial_map_and_fit_its_shape as hard
    ap=argparse.ArgumentParser()
    for k in ('config','parent','normal','cuts','hard','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    started=time.perf_counter_ns();doc=dict(status='entered',flow=[],shells=[],PDE_steps=0,shape_fits=0,
        continuous_reach_certification=False,full_Gauss_solution=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-started;old.save_json(out/'summary.json',finite_tree(doc))
    save()
    try:
        pre,src,prev=hard.prev.read_inputs(a,cfg)
        q=cfg['hard'];prior=json.loads(old.checked(a.hard,q['summary']).read_bytes())
        if prior['state']!=q['state'] or [h['map'] for h in prior['held']]!=q['maps'] or prior['accepted_count']!=6:
            raise ValueError('wrong six-step terminal field')
        with np.load(old.checked(a.hard,q['state']),allow_pickle=False) as f:
            C=f['coefficients'].copy();r=float(f['radius']);tags=f['spatial_tags'].copy()
            if float(f['inner_radius'])!=R0 or int(f['m'])!=M or str(f['parent'])!=cfg['cuts']['state']['sha256']:
                raise ValueError('wrong ambient radial map')
        with np.load(old.checked(a.cuts,cfg['cuts']['state']),allow_pickle=False) as f:
            c=f['coefficients'].copy()
        base=cap.Canonical(src[-1],pre,prev['held'][-1]['pole_cartesian_stretches'],prev['held'][-1]['pole_shape'])
        doc.update(state=q['state'],selected_r=r,source_cut=cfg['cuts']['state'])
        def raw_radius(y):
            v=np.maximum(y-R0,0.)/(5*r-R0)
            if np.max(v)>=1.:raise ValueError('unbounded inverse radius at an observed point')
            return np.where(y<=R0,y,R0+(5*r-R0)*v/(1-v**M)**(1/M))
        for no,m in enumerate(q['maps']):
            d=hard.read_map(a.hard,m);p=hard.prev.jmetric(d,d['j']);jud=prior['held'][no]
            if abs(p['k'].max()-jud['k'])>2e-8 or abs(p['op'].max()-jud['common'])>2e-8:
                raise ValueError('input no longer reproduces the actual marginal peaks')
            H,K,y,labels=flow_rows(pre,d,r);v=VerticalFlow(H,K,y,labels)
            res=dict(level=no,input=m,tag_key=['protected','free','middle waist','pole'],rows=len(H),
                     lambda_interval=active_lambda(H,K,y,labels),monotone=[],peak_locations={})
            for key,fld in [('absolute_curvature',p['k']),('common_error',p['op']),('actual_shear_ratio',
                abs(p['g'][...,1])/np.sqrt(p['g'][...,0]*p['g'][...,2]))]:
                i,j=np.unravel_index(fld.argmax(),fld.shape);xx=d['j'][0,i,j];norm=float(NORM(xx))
                bound=(p['k']*r if key=='absolute_curvature' else fld)
                native=NORM(d['j'][0])<=R0
                res['peak_locations'][key]=dict(t=float(d['t'][i]),u=float(d['u'][j]),
                    value=float(fld[i,j]),radius_after=norm,radius_before=float(raw_radius(norm)),identity=bool(norm<=R0),
                    max_on_identity_part=float(bound[native].max()) if native.any() else None,
                    max_on_modified_part=float(bound[~native].max()) if (~native).any() else None,
                    subset_units='r times curvature' if key=='absolute_curvature' else 'unscaled')
            doc['flow'].append(res);save()
            for k,Mx in enumerate((1.,4.,16.,np.inf)):
                row,f=v.solve(Mx-v.s0)
                row['field']=old.save_npz(out/f'height-flow-{no}-{k}.npz',height=v.y,vertical_component=f,
                        slope_floor=v.s0,slope_ceiling=Mx,source_sha256=np.array(m['sha256']))
                res['monotone'].append(row);save()
        del p
        # The chart checks against stored physical XYZ at the same material
        # labels before any independently registered shell is used.
        d=hard.read_map(a.hard,q['maps'][-1])
        for no,(n,sub) in enumerate(cfg['shell_layouts']):
            basis=cap.Basis(np.array([A]),np.array([0.]),31,False)
            atlas=RegisteredShells(base,basis,c,C,n)
            if list(tags)!=[str(t) for t in atlas.tags]:raise ValueError('different spatial correction order')
            nu=len(d['u'])
            import math
            count=math.gcd(nu,n);j0=np.arange(count)*n//count;j1=np.arange(count)*nu//count
            trows=np.unique(np.linspace(0,len(d['t'])-1,29).astype(int))
            it,ij=np.meshgrid(trows,j0,indexing='ij')
            jj=atlas.jet(d['t'][it],ij)
            yy=hard.radial(jj,r).reshape(6,len(trows),count,3)
            exact=d['j'][:,trows][:,:,j1]
            dif=np.max(NORM(yy-exact),axis=(1,2))
            lev=dict(angular=n,subdivision=sub,reconstructed_six_jet_errors=dif.tolist(),radii=[])
            doc['shells'].append(lev);save()
            if max(dif[:3])>1.e-7 or max(dif[3:])>2.e-4:raise ValueError('Bernstein shell representation disagrees with the saved physical map')
            atlas.prepare(sub)
            for j,s0 in enumerate(cfg['source_spatial_radii']):
                j6,ids=atlas.level(float(s0))
                if j6 is None:lev['radii'].append(dict(radius=s0,bracket_crossings=0));continue
                data=point_data(j6);psi,b,acc=base_law(s0,r) if s0>R0 else (s0,1.,0.)
                actual=curvature_window(data,psi,b,acc,r)
                L=(b/(psi/s0))**2;G=data['g'];dt,du=data['sg'].T
                sd=np.abs(G[:,1]+(L-1)*dt*du)/np.sqrt((G[:,0]+(L-1)*dt**2)*(G[:,2]+(L-1)*du**2))
                i=int(sd.argmax())
                z=dict(radius=s0,bracket_crossings=len(ids),registration_error=float(abs(data['s']-s0).max()),
                    L=L,base_acceleration=acc,actual_mirror_shear=float(sd.max()),shear_tag=ids[i].tolist(),shape=actual,
                    window_at_1e_6=metric_window(data,1e-6),window_at_0_08=metric_window(data,.08),
                    minimum_shear_any_positive_slope=minimum_relative_shear(data,False),
                    minimum_shear_contraction=minimum_relative_shear(data,True))
                for field in ('level_tangent_site','curvature_site','lower_site','upper_site'):actual[field+'_tu']=ids[actual[field]].tolist()
                ia,ib=z['window_at_1e_6']['lower_site'],z['window_at_1e_6']['upper_site']
                z['meter_conflict_tags']=[ids[ia].tolist(),ids[ib].tolist()]
                if z['registration_error']>2e-9:raise ArithmeticError('spatial shell registration failed')
                of=out/f'whole-spatial-shell-{no}-{j}.npz'
                z['points']=old.save_npz(of,tu=ids,unwarped_six=j6,first=data['g'],second_orthonormal=data['B'],
                                        radius_gradient=data['sg'],radial_cosine=data['zeta'])
                lev['radii'].append(z);save()
        doc['status']='complete';save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
