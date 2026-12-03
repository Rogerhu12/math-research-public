"""A signed Cartesian cap inside the previously certified ball.

All changes are affine in the new coefficients at the frozen three-step sphere.
Linearized first and second forms are separated over every angle and station in
each working layout. The two common metric entries at each station are free.
"""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r938_fit_a_spatially_varying_convex_family_of_complete_wide_cap_positions as donor

native,old,hard,cap,gn,prev=donor.native,donor.old,donor.hard,donor.cap,donor.gn,donor.prev
mother=native.mother
A,T,DOT,NORM=donor.A,donor.T,donor.DOT,donor.NORM
ORDER=donor.ORDER
MUL,CONST,INNER,SCALE=native.mul,native.const,native.inner,native.scale


def action(j,v,L):
    x=j/L
    s=INNER(x,x);one=CONST(s);h=one-s
    if np.min(h[0])<=0:raise ArithmeticError('base crossed the fixed global ball')
    q=np.sqrt(h[0])
    root=mother.function(h,q,.5/q,-.25/q**3)
    return L*SCALE(root,v-SCALE(MUL(INNER(x,v),native.inv(one+root)),x))


def primitive(t,u):
    # First three fields are Cartesian unit directions with correct parity.
    # As r -> 0 the two horizontal factors are the actual disk coordinates
    # divided by sqrt(r²+s²). The last two give vertical polar curvatures.
    s=.31;r=T-t
    den=r*r+s*s
    r1=np.array([r/np.sqrt(den),-s*s/den**1.5,-3*s*s*r/den**2.5])
    r2=np.array([r*r/den,-2*r*s*s/den**2,2*s*s*(s*s-3*r*r)/den**3])
    cut=donor.smooth3(t,T-.63,T-.31)
    r2=gn.prod(r2,cut)
    ident=np.stack((np.ones(len(t)),np.zeros(len(t)),np.zeros(len(t))))
    for ax,k,h,sine in [(0,1,r1,False),(1,1,r1,True),(2,0,ident,False),
                          (2,0,r2,False),(2,2,r2,False)]:
        d=np.zeros((6,len(t),len(u),3))
        for j,(a,b) in enumerate(ORDER):
            tr=(np.sin if sine else np.cos)(k*u+b*np.pi/2)*k**b
            d[j,:,:,ax]=h[a,:,None]*tr
        pole=np.zeros((6,1,1,3))
        if ax<2:pole[1+ax,0,0,ax]=1/s
        elif h is ident:pole[0,0,0,2]=1.
        else:pole[3,0,0,2],pole[5,0,0,2]=2/s**2,2*(1 if k==0 else -1)/s**2
        yield d,pole


class Affine(donor.Family):
    def __init__(self,d,pt,L,cfg):
        self.d=d;self.t=t=d['t'];self.u=u=d['u'];self.base=d['j'];self.pole=pt
        self.rt=donor.tables(t,donor.knots(A,T,cfg['radial_breaks']))
        a=donor.tables(np.sin(u)**2,donor.knots(0.,1.,cfg['angle_breaks']))
        dy=np.sin(2*u)[:,None]
        self.au=[a[0],a[1]*dy,a[2]*dy**2+2*a[1]*np.cos(2*u)[:,None]]
        self.nr=self.rt[0].shape[1];self.na=self.au[0].shape[1];self.nd=3
        self.patches=(self.nr-4)*self.na+1
        vals=[];poles=[]
        for v,w in primitive(t,u):
            vals.append(action(self.base,v,L));poles.append(action(pt,w,L))
        allvals=np.asarray(vals);allpoles=np.asarray(poles)
        self.fields,self.extra=allvals[:3],allvals[3:]
        self.poles,self.expole=allpoles[:3],allpoles[3:]
        # Removing the first three clamped cubic rows makes all jets through
        # order two vanish at A. The last four rows share one constant weight.
        self.skip=3*self.na
        self.n=(self.patches-self.skip)*3+2
        self._cache={}
    def six(self,c):
        weights=np.zeros((self.patches,3));weights[self.skip:]=c[:-2].reshape(-1,3)
        j,pt=super().six(weights)
        return j+np.einsum('i,iqtuc->qtuc',c[-2:],self.extra),pt+np.einsum('i,iqtuc->qtuc',c[-2:],self.expole)
    def row(self,i,k,cov):
        out=super().row(i,k,cov).reshape(self.patches,3)[self.skip:].ravel()
        return np.r_[out,np.einsum('iqc,qc->i',self.extra[:,:,i,k],cov)]
    def polar_row(self,cov):
        out=np.zeros(self.n)
        out[-5:]=np.einsum('iqc,qc->i',np.concatenate((self.poles,self.expole))[:,:,0,0],cov)
        return out


def linear_forms(f,P,z):
    j=P['j'];p=f.d['p'][:,None,None]
    dt=z[1];de=z[2]/p
    e,t,n=P['e'],P['T'],P['N']
    rot=np.cross(de,t)+np.cross(e,dt)
    dn=(rot-n*DOT(n,rot)[...,None])/P['area'][...,None]
    dg=np.stack((2*DOT(t,dt),DOT(dt,e)+DOT(t,de),2*DOT(e,de)),axis=-1)
    db=np.stack((DOT(n,z[3])+DOT(dn,j[3]),(DOT(n,z[4])+DOT(dn,j[4]))/p[...,0],
                 (DOT(n,z[5])+DOT(dn,j[5]))/p[...,0]**2),axis=-1)
    a=np.array([1.,1.,.23])
    return old.matrix_entries(dg),old.matrix_entries(db),DOT(z[0],n*a)+DOT(dn,(j[0]-2*f.radius*n)*a)


def white(G):
    return np.linalg.inv(np.linalg.cholesky(G))


def eigend(B,G):
    c=white(G)
    w,v=np.linalg.eigh(c@B@c.swapaxes(-1,-2))
    return w,np.swapaxes(c,-1,-2)@v


def high_pair(source,target,penalty):
    # Compute the largest eigenvalue of target(v)-penalty(u) relative to
    # the fixed physical metric source(u), for every ordered pair. The
    # penalty may be indefinite when the next LP proposal is far away.
    E,F,G=source[...,0,0],source[...,0,1],source[...,1,1]
    out=np.empty(E.shape);idx=np.empty(E.shape,int)
    for i,(e,f,g) in enumerate(zip(E,F,G,strict=True)):
        a=f/g;q=e-f*a
        if q.min()<=0 or g.min()<=0:raise ArithmeticError('base ordered metric lost SPD')
        h,j,k=target[i,:,0,0],target[i,:,0,1],target[i,:,1,1]
        b=(h[None,:]-2*a[:,None]*j+k*a[:,None]**2)/q[:,None]
        c=(j[None,:]-a[:,None]*k)/np.sqrt(q*g)[:,None]
        d=k[None,:]/g[:,None]
        h,j,k=penalty[i,:,0,0],penalty[i,:,0,1],penalty[i,:,1,1]
        b-=((h-2*a*j+a*a*k)/q)[:,None]
        c-=((j-a*k)/np.sqrt(q*g))[:,None]
        d=d-k[:,None]/g[:,None]
        val=(b+d+np.hypot(b-d,2*c))/2
        ix=val.argmax(axis=1)
        idx[i]=ix;out[i]=val[np.arange(len(ix)),ix]
    return out,idx


def picks(v,count):
    # Highest value in disjoint radial/angle sectors plus globally highest cells.
    # Symmetry reduces the denominator to the closed first quadrant.
    nr,nu=v.shape;q=nu//4+1;z=v[:,:q]
    candidates=set(donor.sector_indices(v,min(18,nr),4))
    n=min(count,z.size)
    for flat in np.argpartition(z.ravel(),-n)[-n:]:
        i,k=np.unravel_index(flat,z.shape);candidates.add((int(i),int(k)))
    return sorted(candidates,key=lambda tag:-v[tag])


def trust_fields(f,dj):
    p=f.d['p'][:,None,None];v=f.d['vp'][:,None,None]
    return (dj[1],dj[2]/p,dj[3],(dj[4]-v*dj[2]/p)/p,(dj[5]+p*v*dj[1])/p**2)

def trust_cov(f,i,code,k,sign):
    v,p=f.d['vp'][i],f.d['p'][i];a=np.zeros((6,3))
    for j,value in (((1,1),),((2,1/p),),((3,1),),
                    ((4,1/p),(2,-v/p**2)),((5,1/p**2),(1,v/p)))[code]:
        a[j,k]=sign*value
    return a

def covariance(f,P,i,k,v):
    return f.cov_metric(P,i,k,v)

class Working:
    def __init__(self,f,c,r,norm,fraction,off):
        self.f=f;f.radius=r;self.r=r;self.off=off
        self.n=norm;self.frac=fraction
        self.j,self.pt=f.six(c)
        self.P=prev.jmetric(f.d,self.j);self.G=old.matrix_entries(self.P['g'])
        self.B=old.matrix_entries(self.P['h']);opt=cap.optimum(self.P['g'])
        self.H=np.stack((opt['a'],opt['b']),-1)
        self.flow=DOT(self.P['N'],(self.P['X']-r*self.P['N'])*np.array([1.,1.,.23]))
        self.e,self.ph,self.k=fraction*norm[0],fraction*norm[1],(1+fraction*norm[2])/r
    def generate(self,dc,clock,slack,trust,count):
        f=self.f;P=self.P;n=self.n;r=self.r
        dj,dp=f.six(dc)
        dj-=f.base;dp-=f.pole
        dg,db,df=linear_forms(f,P,dj)
        gl=self.G+dg;bl=self.B+db;h=self.H;hc=clock.reshape(-1,2)
        M=np.zeros_like(self.G);M[...,0,0]=h[:,None,0]*(1+hc[:,None,0]);M[...,1,1]=h[:,None,1]*(1+hc[:,None,1])
        baseH=np.zeros_like(self.G);baseH[...,0,0]=h[:,None,0];baseH[...,1,1]=h[:,None,1]
        row_i=lambda i:[int(self.off[i]),int(self.off[i])+1]
        def R(i,k,v):return covariance(f,P,i,k,v)
        # Each yielded row has the form base + geom.dc + clk.hc - weight*s <= 0.
        # v is normalized in a fixed positive base Gram, including for the
        # moving eigenvector selected by the prospective matrix pencil.
        for sg in (1,-1):
            mul=1+sg*self.e
            mat=sg*(gl-mul*M)
            eig,V=eigend(mat,baseH)
            gap=eig[...,1]-slack*n[0]
            for i,k in picks(gap,count):
                v=V[i,k,:,1];g=f.row(i,k,R(i,k,v))*sg
                co=-sg*mul*h[i]*v*v
                base=sg*(v@self.G[i,k]@v-mul*(h[i]@v**2))
                yield float(gap[i,k]/n[0]),(base,g,row_i(i),co,n[0],'metric')
        # For the phase denominator use G_base to normalize the slack. It
        # can be included exactly before finding the largest ordered ray.
        den=(1+self.ph)*gl+slack*n[1]*self.G
        ff,partner=high_pair(self.G,gl,den)
        for i,k in picks(ff,count):
            k2=int(partner[i,k]);_,V=eigend(gl[i,k2]-den[i,k],self.G[i,k])
            v=V[:,-1]
            base=v@(self.G[i,k2]-(1+self.ph)*self.G[i,k])@v
            g=f.row(i,k2,R(i,k2,v))-(1+self.ph)*f.row(i,k,R(i,k,v))
            gap=v@(gl[i,k2]-(1+self.ph)*gl[i,k])@v-slack*n[1]
            yield float(gap/n[1]),(base,g,[],[],n[1],'phase')
        for sg in (1,-1):
            mat=sg*bl-self.k*gl
            eig,V=eigend(mat,self.G);weight=n[2]/r
            for i,k in picks(eig[...,1],count):
                v=V[i,k,:,1]
                # cov_shape with eigen=0 returns the derivative of v^T B v
                co=sg*f.cov_shape(P,i,k,v,0.)-self.k*R(i,k,v)
                base=v@(sg*self.B[i,k]-self.k*self.G[i,k])@v
                yield float(eig[i,k,1]/weight-slack),(base,f.row(i,k,co),[],[],weight,'curvature')
        floor=.04
        for i,k in picks(floor-self.flow-df,min(4,count))[:5]:
            base=floor-self.flow[i,k]
            yield float((base-df[i,k])/.05),(base,-f.row(i,k,f.cov_flow(P,i,k,r)),[],[],0.,'flow')
        if np.any(dc):
            for code,z in enumerate(trust_fields(f,dj)):
                bound=trust[code];mag=np.max(abs(z),axis=-1)/bound-1.
                for i,k in picks(mag,min(8,count))[:16]:
                    ax=int(np.argmax(abs(z[i,k])));sg=1 if z[i,k,ax]>=0 else -1
                    co=trust_cov(f,i,code,ax,sg)
                    yield float(mag[i,k]),(-bound,f.row(i,k,co),[],[],0.,'step')
        # The regular Cartesian pole has diagonal G and B. Read its
        # prospective entries directly in the chart, without dividing by p.
        q=donor.read_pole(self.pt);v=q['stretch'];b=self.pt[[3,5],0,0,2]
        dv=np.array([dp[1,0,0,0],dp[2,0,0,1]])
        db=dp[[3,5],0,0,2]
        for a in range(2):
            other=1-a;cv=np.zeros((6,3));cv[1+a,a]=2*v[a]
            gg=self.f.polar_row(cv)
            cv=np.zeros((6,3));cv[1+other,other]=2*v[other];gg2=f.polar_row(cv)
            base=v[a]**2-(1+self.ph)*v[other]**2;w=n[1]*v[other]**2
            gap=base+2*v[a]*dv[a]-(1+self.ph)*2*v[other]*dv[other]-w*slack
            yield float(gap/w),(base,gg-(1+self.ph)*gg2,[],[],w,'polar phase')
            base=(1-self.e)*v[a]**2-(1+self.e)*v[other]**2
            w=n[0]*sum(v*v)
            gap=base+(1-self.e)*2*v[a]*dv[a]-(1+self.e)*2*v[other]*dv[other]-w*slack
            yield float(gap/w),(base,(1-self.e)*gg-(1+self.e)*gg2,[],[],w,'polar common')
            for sg in (1,-1):
                cv=np.zeros((6,3));cv[3+2*a,2]=sg
                base=sg*b[a]-self.k*v[a]**2;w=n[2]*v[a]**2/r
                gap=base+sg*db[a]-self.k*2*v[a]*dv[a]-w*slack
                yield float(gap/w),(base,f.polar_row(cv)-self.k*gg,[],[],w,'polar curvature')

def derivative_rows(kn):
    nr=len(kn)-4
    eye=np.eye(nr)
    d=3*np.diff(eye,axis=0)/(kn[4:4+nr-1]-kn[1:1+nr-1])[:,None]
    dd=2*np.diff(d,axis=0)/(kn[4:4+nr-2]-kn[2:2+nr-2])[:,None]
    return (eye,d,dd)


def coefficient_bounds(f,cfg):
    # Five complete coefficient-net constraints on each physical step. The
    # tensor B-spline and its scalar derivatives are convex combinations of
    # these exact linear differences. Cartesian jet trust is separated below.
    R=derivative_rows(donor.knots(A,T,cfg['radial_breaks']))
    U=derivative_rows(donor.knots(0.,1.,cfg['angle_breaks']))
    rules=cfg['coefficient_derivative_limits']
    mats=[];limits=[]
    ids=np.arange(f.nr*f.na).reshape(f.nr,f.na)
    ids[:3]=-1
    ids[3:-4]=np.arange((f.nr-7)*f.na).reshape(-1,f.na)
    ids[-4:]=(f.nr-7)*f.na
    rows=np.flatnonzero(ids.ravel()>=0)
    sw=sparse.csr_matrix((np.ones(len(rows)),(rows,ids.ravel()[rows])),shape=(f.nr*f.na,f.patches-f.skip))
    for (i,j),bound in zip(((1,0),(2,0),(0,1),(0,2),(1,1)),rules,strict=True):
        mat=sparse.kron(R[i],U[j],format='csr')@sw
        mat=sparse.kron(mat,sparse.eye(3),format='csr')
        mat=sparse.hstack((mat,sparse.csr_matrix((mat.shape[0],2))),format='csr')
        mats.append(mat);limits.append(np.full(mat.shape[0],bound))
    return sparse.vstack(mats,format='csr'),np.concatenate(limits)


def trust_lp(rows,ne,nc,c,op,net,factor):
    # Variables dc, the two free diagonal metric corrections on each shared
    # station, |dc|, and the common dimensionless physical slack.
    total=2*ne+nc+1;last=total-1;ri=[];ci=[];vv=[];rhs=[]
    for t,(b,g,hs,h,w,_) in enumerate(rows):
        idx=np.flatnonzero(g)
        ri.extend([t]*(len(idx)+len(hs)+int(w>0)))
        ci.extend(idx);vv.extend(g[idx]);ci.extend(hs);vv.extend(h)
        if w>0:ci.append(last);vv.append(-w)
        rhs.append(-b)
    J=sparse.coo_matrix((vv,(ri,ci)),shape=(len(rows),total)).tocsr()
    eye=sparse.eye(ne,format='csr');none=sparse.csr_matrix((ne,nc))
    zd=sparse.csr_matrix((ne,1))
    p=sparse.hstack((eye,none,-eye,zd),format='csr')
    m=sparse.hstack((-eye,none,-eye,zd),format='csr')
    mat,tol=net;W=sparse.hstack((mat,sparse.csr_matrix((len(tol),total-ne))),format='csr')
    bnd=op['coefficient_bound']
    lim=op['step_coefficient_bound']*factor
    lb=np.r_[np.maximum(-bnd-c,-lim),np.full(nc,-.12),np.zeros(ne),-1.]
    ub=np.r_[np.minimum(bnd-c,lim),np.full(nc,.12),np.full(ne,lim+1e-8),2.]
    objective=np.r_[np.zeros(ne+nc),np.full(ne,op['l1']/ne),1.]
    ans=linprog(objective,A_ub=sparse.vstack((J,p,m,W,-W),format='csr'),
                b_ub=np.r_[rhs,np.zeros(2*ne),tol*factor,tol*factor],
                bounds=np.column_stack((lb,ub)),method='highs',options=dict(time_limit=100.))
    meta=dict(success=bool(ans.success),status=int(ans.status),message=ans.message,
              rows=len(rows),coefficient_bound_rows=2*len(tol),nnz=int(J.nnz))
    if not ans.success:return None,meta
    meta.update(slack=float(ans.x[-1]),objective=float(ans.fun),max_dc=float(abs(ans.x[:ne]).max()))
    return ans.x,meta


def exchange(models,c,coords,op,net,factor):
    ne=len(c);nc=2*len(coords);slack=1-op['goal_fraction']
    dc=np.zeros(ne);hc=np.zeros(nc)
    rows=[];logs=[];best=None;best_deficit=np.inf
    for it in range(op['exchange_rounds']+1):
        gaps=[];new=[]
        for m in models:
            local=hc[m.clock_ids]
            gathered=list(m.generate(dc,local,slack,np.asarray(op['jet_trust'])*factor,op['extra_peaks']))
            gaps.extend((v,row[-1]) for v,row in gathered)
            for v,row in gathered:
                if (it==0 and row[-1]!='step') or v>op['separation_tolerance']:new.append(row)
        worst=max(gaps);maxima={tag:max(v for v,h in gaps if h==tag) for tag in sorted(set(tag for v,tag in gaps))}
        deficit=max(0.,worst[0])
        logs.append(dict(index=it,worst=float(worst[0]),kind=worst[1],by_kind=maxima,retained=len(new)))
        if it and np.isfinite(deficit) and deficit<best_deficit:
            best=dc.copy();best_deficit=deficit
        if (it and deficit<=op['separation_tolerance']) or it==op['exchange_rounds']:break
        rows.extend(new)
        sol,meta=trust_lp(rows,ne,nc,c,op,net,factor);logs[-1]['lp']=meta
        if sol is None:break
        dc=sol[:ne];hc=sol[ne:ne+nc];slack=float(sol[-1])
    return best,logs,best_deficit if best is not None else None


def true_room(base,L,c):
    # At every material label the horizontal factors are at most one and
    # the last two vertical polar factors are at most one. |c| <= sum of
    # component maxima using the convex tensor weights.
    raw=c[:-2].reshape(-1,3)
    eta=sum((Fraction.from_float(float(abs(raw[:,j]).max())) for j in range(3)),Fraction())
    eta+=sum((abs(Fraction.from_float(float(z))) for z in c[-2:]),Fraction())
    if not eta<Fraction(1,2):raise ValueError('uncertified affine coefficient room')
    top=Fraction(base['D_upper_exact']);ll=Fraction.from_float(float(L))
    hh=1-(top/(2*ll))**2;new=hh*(1-2*eta)
    if not 0<new<1:raise ArithmeticError('nonpositive continuous room')
    sq=4*ll**2*(1-new);den=2**56
    bound=Fraction(math.isqrt(sq.numerator*den**2//sq.denominator)+1,den)
    # At exactly zero retain the original rational upper radius.
    if not eta:bound=top
    return dict(h_lower=float(np.nextafter(float(new),-np.inf)),eta_upper_exact=str(eta),D_upper_exact=str(bound),
                D_upper=float(np.nextafter(float(bound),np.inf)),macro_lower=float(np.nextafter(float(Fraction(9323,10000)/bound),-np.inf)))


def check_independent(ctx,opt,ts,nu,h,c):
    parent,ctrl,radial,oldr,four,steps,etas,plans,L,weights,blend=ctx
    u=2*np.pi*np.arange(nu)/nu
    def get(tt):
        j=native.replay(parent,ctrl,radial,oldr,four,steps,etas,tt,nu,L)
        p=np.zeros((6,1,1,3))
        b=donor.Family(dict(t=tt,u=u,j=j),p,plans,L,blend)
        j,pt=b.six(weights)
        return Affine(dict(t=tt,u=u,j=j),pt,L,opt).six(c)[0]
    J=get(ts);ps=[get(ts+x*h)[0] for x in (-2,-1,1,2)]
    def d1(a,k):return (a[0]-8*a[1]+8*a[2]-a[3])/(12*k)
    def d2(a,y,k):return (-a[0]+16*a[1]-30*y+16*a[2]-a[3])/(12*k*k)
    def ang(y):return [np.roll(y,-i,axis=1) for i in (-2,-1,1,2)]
    du=2*np.pi/nu;xt=d1(ps,h);x=J[0]
    y=[xt,d1(ang(x),du),d2(ps,x,h),d1(ang(xt),du),d2(ang(x),x,du)]
    return dict(n=nu,h=h,t=ts,max_five=[float(NORM(a-b).max()) for a,b in zip(y,J[1:],strict=True)])

def joint_clocks(series,read):
    # Fit one diagonal metric to the union of ALL available material tags
    # at each equal radius. The held files' separate optima remain useful
    # as grid diagnostics. Unique radii already have their full input clock.
    group={}
    for k,(t,g,a,b,error) in enumerate(series):
        for i,x in enumerate(t):group.setdefault(float(x),[]).append((k,i))
    clock=[];worst=0.;location=None;count=0
    for t,rows in sorted(group.items()):
        k,i=rows[0];ab=[series[k][2][i],series[k][3][i]];err=series[k][4][i]
        if len(rows)>1:
            g=np.concatenate([series[k][1][i] for k,i in rows],axis=0)
            z=cap.optimum(g[None]);ab=[z['a'][0],z['b'][0]];err=z['error'][0];count+=1
        if err>worst:worst=float(err);location=t
        clock.append((t,*ab))
    return dict(common=max(worst,*[v['common'] for v in read]),worst_free_t=location,
                joint_radii=count,free_angles_scope='union at equal working or held physical stations'),np.asarray(clock)


def run(args,cfg,out,doc,save):
    pre,src,early=prev.read_inputs(args,cfg)
    hold=cfg['convex'];oldfit=json.loads(old.checked(args.convex,hold['summary']).read_bytes())
    if (oldfit['status']!='complete' or oldfit['accepted']!=3 or oldfit['state']!=hold['state'] or
        [v['file'] for v in oldfit['held']]!=hold['maps'] or oldfit['source']!=cfg['returned']['state']):
        raise ValueError('Different accepted complete convex sphere')
    with np.load(old.checked(args.convex,hold['state']),allow_pickle=False) as z:
        weights=z['coefficients'].copy();r=float(z['radius']);L=float(z['L'])
        if (str(z['source'])!=cfg['returned']['state']['sha256'] or str(z['physical_plans'])!=cfg['returned']['plans']['sha256']
            or not np.array_equal(z['radial_breaks'],cfg['blend']['radial_breaks'])
            or not np.array_equal(z['angle_breaks'],cfg['blend']['angle_breaks'])
            or float(z['multiplier'])!=cfg['blend']['paid_multiplier']
            or float(z['spatial_amplitude'])!=cfg['blend']['spatial_amplitude']
            or float(z['donor_eta'])!=cfg['blend']['donor_eta'] or r!=.306
            or L!=float(np.nextafter(5*r,0.))):raise ValueError('Changed convex-position geometry')
    with np.load(old.checked(args.paid,cfg['returned']['plans']),allow_pickle=False) as z:plans=z['native_coefficients'].copy()
    with np.load(old.checked(args.returned,cfg['returned']['state']),allow_pickle=False) as z:
        steps=z['increments'].copy();etas=z['etas'].copy();four=z['old_four'].copy();oldr=float(z['original_radius'])
    with np.load(old.checked(args.hard,cfg['hard']['state']),allow_pickle=False) as z:radial=z['coefficients'].copy()
    with np.load(old.checked(args.cuts,cfg['cuts']['state']),allow_pickle=False) as z:ctrl=z['coefficients'].copy()
    room=oldfit['final_room']
    if room!=native.cap_room(oldr,r,[*etas,cfg['blend']['donor_eta']]):raise ValueError('changed global room')
    parent=cap.Canonical(src[-1],pre,early['held'][-1]['pole_cartesian_stretches'],early['held'][-1]['pole_shape'])
    context=(parent,ctrl,radial,oldr,four,steps,etas,plans,L,weights,cfg['blend'])
    PP=old.physical(pre,pre['j'],protected=True)
    flow=mother.Axial(np.array([0.,2.]),np.array([0.,.46]))
    pre['fmin']=float(native.test_flow(PP['X'],PP['N'],r,flow).min())
    pre['D_lower']=2*float(NORM(pre['j'][0]).max())
    pre['sigma_min']=float(DOT(PP['X'],PP['N']).min())
    pre['prefix_phase_upper']=2*7.712e-7/(1-7.712e-7)
    data=[hard.read_map(args.convex,m) for m in hold['maps']]
    op=cfg['affine']
    def subset(d,inds):
        v=hard.clipped(d,inds);v['vp']=np.gradient(d['p'],d['t'],edge_order=2)[inds];return v
    work=[subset(d,hard.prime_indices(d)) for d in data[:2]]
    fine=data[2];target=donor.fine_stations(fine)['t']
    # Add known extremal radii from every held map. The same full 384
    # angles are used at all these radii, and all denominator pairs survive.
    active=[abs(fine['t']-t).argmin() for t in np.r_[target,.4916905,.9622193311936881,.9782454402516241]]
    work.append(subset(fine,np.unique(active)))
    fs=[Affine(d,donor.pole_chart(d),L,op) for d in work]
    ne=fs[0].n;c=np.zeros(ne);coords=np.unique(np.concatenate([v.t for v in fs]));nc=len(coords)
    net=coefficient_bounds(fs[0],op)
    def measure(v):
        result=[];series=[]
        for f in fs:
            a,b=donor.readings(f,v,r,pre);result.append(a)
            series.append((f.t,b[0]['g'],b[1]['a'],b[1]['b'],b[1]['error']))
        joint,_=joint_clocks(series,result)
        for a in result:a['layout_common']=a['common'];a['common']=joint['common']
        return result
    def save_state():
        doc['state']=old.save_npz(out/'signed-affine-cap-state.npz',coefficients=c,
            parent=hold['state']['sha256'],L=L,radius=r,radial_breaks=op['radial_breaks'],
            angle_breaks=op['angle_breaks'],global_room_exact=true_room(room,L,c)['D_upper_exact'])
        save()
    doc.update(source=hold['state'],starting_room=room,control_dimension=ne,
               free_common_clocks_and_radii=2*nc,operator='three full matrix pencils',
               working=[[len(f.t),len(f.u)] for f in fs],derivative_limits=op['coefficient_derivative_limits'],
               steps=[],new_Cauchy_evolutions=0,repeated_convex_fits=0,repeated_Schur_trials=0)
    save_state()
    z=measure(c);norm=np.maximum(np.max([donor.win(t) for t in z],axis=0),[.01,.02,.02])
    doc.update(initial=z,normalizers=norm);save()
    retry=0
    for it in range(op['iterations']):
        models=[]
        for f in fs:
            ii=np.searchsorted(coords,f.t)
            if not np.array_equal(coords[ii],f.t):raise ArithmeticError('changed common material labels')
            mod=Working(f,c,r,norm,op['goal_fraction'],2*ii+ne)
            mod.clock_ids=np.stack((2*ii,2*ii+1),axis=-1).ravel()
            models.append(mod)
        # Every repeated physical station uses one identical reference G and
        # one pair of corrections across ALL three working layouts. Include
        # every available angle sample when minimizing the shared aspect.
        groups={}
        for m in models:
            for i,key in enumerate(m.f.t):groups.setdefault(float(key),[]).append((m,i))
        shared=0
        for group in groups.values():
            if len(group)>1:
                gg=np.concatenate([m.P['g'][i] for m,i in group],axis=0)
                fitted=cap.optimum(gg[None]);ab=[float(fitted['a'][0]),float(fitted['b'][0])]
                for m,i in group:m.H[i]=ab
                shared+=1
        step=dict(index=it,before=donor.loss(z,norm),trials=[],joint_stations=shared);doc['steps'].append(step);save()
        direction,report,defect=exchange(models,c,coords,op,net,.55**retry)
        step.update(exchange=report,all_site_linear_max_violation=defect);save()
        if direction is None:break
        step['proposal']=old.save_npz(out/f'whole-affine-plan-{it}.npz',delta=direction,parent=doc['state']['sha256'])
        save()
        best=None
        for fraction in op['fractions']:
            candidate=c+fraction*direction
            try:
                val=measure(candidate);score=donor.loss(val,norm);window=true_room(room,L,candidate)
                rec=dict(f=fraction,score=score,working=val,room=window)
                if min(x['flow'] for x in val)>.04 and score<step['before']-1e-7 and (best is None or score<best[0]):
                    best=score,candidate,val,fraction
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:rec=dict(f=fraction,error=repr(exc))
            step['trials'].append(rec);save()
        if best is None:
            step['accepted']=0;retry+=1;save()
            if retry>=2:break
        else:
            sc,c,z,frac=best;step.update(accepted=frac,after=sc);doc['accepted']+=1;retry=0;save_state()
    del models,fs
    held_series=[]
    for i,d in enumerate(data):
        view=Affine(d,donor.pole_chart(d),L,op);v,D=donor.readings(view,c,r,pre);j,pt=view.six(c)
        q=donor.read_pole(pt);deep,_=native.evaluate(d,pre,j,pt,r,flow,True)
        v.update(source=hold['maps'][i],chord=deep['chord'],motion=gn.motion(d,j),room=true_room(room,L,c),
                 file=old.save_npz(out/f'signed-affine-full-position-{i}.npz',t=d['t'],u=d['u'],p=d['p'][None],
                 X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],pole=q['pole'],
                 pole_shape=q['pk'],pole_cartesian_stretches=q['stretch'],
                 clock_squared=D[1]['a'],radius_squared=D[1]['b']*d['p']**2))
        held_series.append((view.t,D[0]['g'],D[1]['a'],D[1]['b'],D[1]['error']))
        doc['held'].append(v);save();del view,D
    doc['joint_held'],clock=joint_clocks(held_series,doc['held'])
    doc['joint_clock_file']=old.save_npz(out/'one-common-metric-at-all-observed-latitudes.npz',
        t=clock[:,0],clock_squared=clock[:,1],normalized_angular_entry=clock[:,2])
    save()
    tt=np.array([A+.004,.32,.386,.4916905,.509508,.58,.62567104,.685,.9622193312,.97824544,1.18,1.4732,T-.05])
    for nu,h in op['independent']:
        doc['checks'].append(check_independent(context,op,tt,nu,h,c));save()
    doc.update(status='complete',room=true_room(room,L,c));save()


def main():
    parser=argparse.ArgumentParser()
    for key in ('config','parent','normal','cuts','hard','paid','returned','convex','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns();doc=dict(status='entered',accepted=0,held=[],checks=[],steps=[],continuous_metric_or_tube=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tick
        p=out/'summary.json';tmp=p.with_suffix('.tmp')
        tmp.write_text(json.dumps(doc,allow_nan=False,default=donor.arrjson)+'\n');tmp.replace(p)
    save()
    try:run(a,cfg,out,doc,save)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
