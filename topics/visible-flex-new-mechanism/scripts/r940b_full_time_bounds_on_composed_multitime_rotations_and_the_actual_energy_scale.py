"""Time-local scale and derivative bounds for the actual composed physical orbit."""
import numpy as np
from r940b_continue_the_two_true_mean_paths_by_nonaffine_anchor_response_and_positive_physical_frames import label
from r940b_full_time_secants_and_physical_replay_of_the_measured_dirichlet_energy_orbit import SpatialRows,size
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Orbit:
    def __init__(self,prior,operators,windows,gain,first,first_gain,energy=None):
        self.original=prior;self.model=prior.model;self.ops=list(operators);self.windows=list(windows)
        self.gain=float(gain);self.first=first;self.first_gain=float(first_gain)
        self.energy=energy;self.first_time=min(b for a,b in self.windows)
        if len(self.ops)!=len(self.windows) or any(not 0<=a<b<=1 for a,b in self.windows):
            raise ValueError('invalid physical control window')
        self.cache={};self.wave=None;self.wave_gain=0.
        self.first_generators=[(prior.gain,prior.a)]
        if first is not None:self.first_generators.append((self.first_gain,first))

    def geometric(self,z):
        q,S,c=self.model.geometric(z);_,_,old=self.original.geometric(z)
        if z==0.:return q,S,old
        w=(c+old).ravel()
        for op,(a,b) in zip(self.ops,self.windows,strict=True):
            u=np.clip((z-a)/(b-a),0.,1.);h=u**3*(10.+u*(-15.+6.*u))
            w=op.apply(self.gain*h,w)
        e=self.first_time
        if self.first is not None and z<e:
            h=z*(1-z/e)**3
            w=self.first.apply(self.first_gain*h,w)
        return q,S,w.reshape(c.shape)-c

    def scale(self,z):
        if z==0.:return 1.
        if self.energy is None:return self.original.scale(z)
        if z not in self.cache:self.cache[z]=self.energy.scale(self,z)
        return self.cache[z]

    def derivative_bounds(self,j,v0,v1):
        n=self.model.segments;lo=(j+v0)/n;hi=(j+v1)/n;old=self.original;g=abs(old.gain)
        old0=min(2.,g*hi*(old.a.norm+hi*old.b.norm));old1=g*(old.a.norm+2*hi*old.b.norm)/n
        old2=old1**2+2*g*old.b.norm/n**2
        added0=added1=added2=0.
        for op,(a,b) in zip(self.ops,self.windows,strict=True):
            v=np.clip((hi-a)/(b-a),0.,1.);w=abs(self.gain)*op.norm
            added0+=w*v**3*(10.+v*(-15.+6.*v))
            if lo<b and hi>a:
                dt=n*(b-a);added1+=1.875*w/dt;added2+=6*w/dt**2
        if self.first is not None and lo<self.first_time:
            # h=z(1-z/e)^3 has |h|<=min(z,e), |h'|<=1, |h''|<=6/e.
            w=abs(self.first_gain)*self.first.norm
            added0+=w*min(hi,self.first_time);added1+=w/n;added2+=6*w/(n**2*self.first_time)
        return min(2.,old0+added0),old1+added1,old2+added2+added1**2+2*old1*added1


def base_bounds(A,B,G,m,path,j,lo,hi):
    a,b=m.P[j:j+2];P0=(1-lo)*a+lo*b;P1=(1-hi)*a+hi*b
    dS=np.linalg.norm(b-a);r=np.sqrt(min(np.linalg.eigvalsh(P0)[0],np.linalg.eigvalsh(P1)[0]))
    if not r>0:raise ValueError('nonpositive measured physical frame')
    s=np.sqrt(max(np.linalg.eigvalsh(P0)[-1],np.linalg.eigvalsh(P1)[-1]));sd=dS/(2*r);sdd=sd**2/r
    u0=m.from0+m.fromq@m.nodes[j];du=m.fromq@(m.nodes[j+1]-m.nodes[j])
    q=max(np.linalg.norm(u0+lo*du),np.linalg.norm(u0+hi*du));dq=np.linalg.norm(du)
    c=q*s;cd=dq*s+q*sd;cdd=2*dq*sd+q*sdd
    u,v,w=path.derivative_bounds(j,lo,hi)
    t=np.maximum(size(A+lo*B),size(A+hi*B));tt=size(B);pp=size(G)
    return t*s+pp*u*c,tt*s+t*sd+pp*(v*c+u*cd),2*tt*sd+t*sdd+pp*(w*c+2*v*cd+u*cdd)


def scale_bounds(path,j,lo,hi):
    source=path if path.energy is not None else path.original
    if source.energy is None:return 1.,0.,0.
    en=source.energy;a,b,g=en.segments[j]
    # size() is the Frobenius norm for both compressed energy factors and physical jets.
    v,d,h=base_bounds(a,b,g,source.model,source,j,lo,hi)
    mid=(j+(lo+hi)/2)/source.model.segments;central=np.linalg.norm(en.gradients(source,mid))
    low=max(0.,central-(hi-lo)*d/2)**2+en.epsilon
    scale=np.sqrt((en.initial+en.epsilon)/low)
    first=scale*v*d/low
    second=scale*(3*(v*d/low)**2+(d*d+v*h)/low)
    return scale,first,second


class AllTimeRows(SpatialRows):
    def wave_tangents(self,field):
        if not hasattr(self,'wave_cache'):self.wave_cache={}
        if field not in self.wave_cache:
            self.wave_cache[field]=[self.atlas.L@np.stack([self.atlas.B[j]@c for j in (1,2)],axis=1) for c in field.C]
        return self.wave_cache[field]

    def read(self,path,t):
        z=self.m.clock(t);y=super().read(path,t)*path.scale(z)
        if path.wave is not None:y=y+path.wave_gain*self.atlas.delta(path.wave.at(path.wave.C,z))
        return y

    def gram(self,path,z,j):
        a=super().gram(path,z,j)*path.scale(z)
        if path.wave is not None:a=a+path.wave_gain*path.wave.at(self.wave_tangents(path.wave),z)
        return a

    @measured('B11_composed_whole_space_scale_and_Cayley_path_with_restricted_time_second_derivatives')
    def envelope(self,path,parts):
        peak=-1.;where=None;remainder=0.;n=self.m.segments
        for j in range(n):
            A=self.tangent[j];B=self.tangent[j+1]-A
            left=self.gram(path,j/n,j)
            for k in range(parts):
                lo,hi=k/parts,(k+1)/parts
                right=self.gram(path,(j+hi)/n,j)
                v,d,h=base_bounds(A,B,self.gradient,self.m,path,j,lo,hi)
                r,rd,rdd=scale_bounds(path,j,lo,hi)
                budget=r*h+2*rd*d+rdd*v
                if path.wave is not None:
                    table=self.wave_tangents(path.wave)
                    budget=budget+abs(path.wave_gain)*path.wave.second_bounds(table,(j+lo)/n,(j+hi)/n,n)
                error=budget/(8*parts**2)
                remainder=max(remainder,float(np.max(error)))
                a=np.linalg.eigvalsh(left@left.swapaxes(1,2));b=np.linalg.eigvalsh(right@right.swapaxes(1,2))
                step=size(right-left);floor=np.minimum(a[:,0],b[:,0])-.25*step**2
                ceil=np.maximum(a[:,-1],b[:,-1])
                bound=np.maximum(ceil-1,1-floor)+2*np.sqrt(ceil)*error+error**2
                i=int(np.argmax(bound))
                if bound[i]>peak:
                    peak=float(bound[i]);where=dict(segment=j,subcell=(k,k+1,parts),
                        material=label(self.atlas.g,int(self.atlas.ids[i])),scale_upper=float(r),
                        scale_first=float(rd),scale_second=float(rdd))
                left=right
        return peak,where,remainder


def additive_bounds(wave,table,lo,hi,n):
    v=d=h=0.
    for j,(a,b) in enumerate(zip(wave.knots[:-1],wave.knots[1:],strict=True)):
        if a>=hi or b<=lo:continue
        change=size(table[j+1]-table[j]);dt=n*(b-a)
        v=np.maximum(v,np.maximum(size(table[j]),size(table[j+1])))
        d=np.maximum(d,1.875*change/dt);h=np.maximum(h,6.*change/dt**2)
    return v,d,h


@measured('B11_between_time_normal_disks_at_both_ends_of_carried_ordered_physical_contacts')
def contact_intervals(rows,path,pairs,D,parts=6,max_depth=3):
    """Track the inherited physical labels in geometric segment time. All reported bounds use floating arithmetic."""
    if not pairs:return dict(positional_pair_count=0,measured_max_defect=None,unresolved_time_cells=0)
    a=rows.atlas;m=rows.m;n=m.segments
    src,dst,sg,ori=map(np.asarray,zip(*pairs,strict=True))
    src=src.astype(int);dst=dst.astype(int);sign=(sg*ori).astype(float)
    d0=[(Y[dst,0]-Y[src,0])[:,None,:] for Y in rows.base]
    Gd=np.asarray((a.B[0][dst]-a.B[0][src])@m.lift)[:,None,:];Gt=rows.gradient[src]
    tt=[v[src] for v in rows.tangent]
    if path.wave is not None:
        wt=[X[src] for X in rows.wave_tangents(path.wave)]
        wd=[np.asarray((a.B[0][dst]-a.B[0][src])@c)[:,None,:] for c in path.wave.C]
    tau=.1*D;active=np.arange(len(src));peak=-np.inf;arg=None;upper=-np.inf;unc=0;tested=0
    edges=0;bound_finite=True
    for j in range(n):
        ad=d0[j];bd=d0[j+1]-ad;at=tt[j];bt=tt[j+1]-at;cache={}
        def evaluate(u):
            nonlocal peak,arg,tested
            if u in cache:return cache[u]
            z=(j+u)/n;_,frame,dc=path.geometric(z);r=path.scale(z)
            d=r*((ad+u*bd)@frame+Gd@dc);t=r*((at+u*bt)@frame+Gt@dc)
            if path.wave is not None:
                d+=path.wave_gain*path.wave.at(wd,z);t+=path.wave_gain*path.wave.at(wt,z)
            d=d[:,0];area=np.cross(t[:,0],t[:,1]);mod=np.linalg.norm(area,axis=1)
            if np.any(mod<=0.) or not np.isfinite(mod).all():raise ArithmeticError('singular normal at a carried label')
            f=2*tau*sign*np.einsum('nd,nd->n',area/mod[:,None],d)-np.sum(d*d,axis=1)
            if not np.isfinite(f).all():raise ArithmeticError('nonfinite ordered ball at a carried label')
            h=int(np.argmax(f))
            if f[h]>peak:
                peak=float(f[h]);arg=dict(segment=j,fraction=float(u),geometric_time=float(z),
                    source=label(a.g,int(a.ids[src[h]])),target=label(a.g,int(a.ids[dst[h]])),sign=int(sg[h]))
            cache[u]=(f,mod);tested+=1
            return cache[u]
        def bound(A,B,G,w,lo,hi,scale):
            v,d,h=base_bounds(A,B,G,m,path,j,lo,hi);r,dr,ddr=scale
            vs,ds,hs=r*v,r*d+dr*v,r*h+2*dr*d+ddr*v
            if w is not None:
                p,q,e=additive_bounds(path.wave,w,(j+lo)/n,(j+hi)/n,n);aa=abs(path.wave_gain)
                vs+=aa*p;ds+=aa*q;hs+=aa*e
            return vs,ds,hs
        todo=[(k/parts,(k+1)/parts,0,active) for k in range(parts)]
        while todo:
            lo,hi,depth,ii=todo.pop();mid=(lo+hi)/2
            fl,_=evaluate(lo);fr,_=evaluate(hi);fm,area=evaluate(mid);s=scale_bounds(path,j,lo,hi)
            x,x1,x2=bound(ad,bd,Gd,wd if path.wave is not None else None,lo,hi,s)
            t,t1,t2=bound(at,bt,Gt,wt if path.wave is not None else None,lo,hi,s)
            u1=t*t1;u2=t*t2+t1*t1
            low=area-.5*(hi-lo)*u1;valid=low>0.
            den=np.where(valid,low,1.);n1=u1/den;n2=u2/den+3*n1*n1
            second=2*(x1*x1+x*x2)+2*tau*(n2*x+2*n1*x1+x2)
            # Apply the secant bound separately to the left/right half so that the actual midpoint participates.
            up=np.where(valid,np.maximum(np.maximum(fl,fr),fm)+(hi-lo)**2*second/32.,np.inf)
            split=ii[(up[ii]>0.)&(depth<max_depth)]
            stop=ii[~np.isin(ii,split)];edges+=len(stop);unc+=int(np.count_nonzero(up[stop]>0.))
            if len(stop):
                bound_finite=bound_finite and bool(np.isfinite(up[stop]).all())
                upper=max(upper,float(np.max(up[stop])))
            if len(split):todo.extend(((lo,mid,depth+1,split),(mid,hi,depth+1,split)))
    return dict(positional_pair_count=len(src),distinct_time_evaluations=tested,terminal_pair_time_cells=edges,
                measured_max_defect=peak,measured_peak=arg,unresolved_time_cells=unc,
                floating_whole_time_upper=upper if bound_finite else None,
                scope='listed ordered pairs at the pooled sampled initial diameter; interval rounding and all material labels remain open')
