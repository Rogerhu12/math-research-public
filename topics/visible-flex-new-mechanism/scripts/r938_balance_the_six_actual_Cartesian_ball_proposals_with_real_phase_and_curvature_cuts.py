"""Correct the actual whole wide cap using its six already computed fields.

The search reads the nonzero plans. It builds a limited physical correction
space from their broad radial/angular components and clamped smooth modes.
Worst curvature, metric, circle-pair, origin-ball and normal-chord rows come
from real positions. A common radius is free in [0.3005,0.3065]. Every trial
uses the same single C2 cap and full nonlinear geometry.
"""
import argparse,json,time,traceback
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r938_continue_the_complete_free_polar_cap_with_a_whole_origin_ball_and_physical_thickness as prev
from r938_continue_the_complete_free_polar_cap_with_a_whole_origin_ball_and_physical_thickness import cap,gn,old,DOT,NORM,A
RLOW=.3005
RHIGH=.3065
def space(b,plans):
    C=[];M=b.n;g=np.array([np.mean(b.knots[i+1:i+4]) for i in b.use])
    for ax,ms in enumerate(b.modes):
        n0=b.edges[ax];s=len(g)*len(ms);p0=n0+s;ps=gn.polar_modes(ax)
        # Broad clamped modes in the same genuine spline/pole space.
        for mu,width in ((.347,.038),(.390,.055),(.474,.082),(.59,.12),(.795,.16),(1.02,.18),(1.277,.17),(1.496,.13),(1.66,.11)):
            v=np.exp(-.5*((g-mu)/width)**2)
            for j,m in enumerate(ms):
                if m>9:continue
                y=np.zeros(M);y[n0+j:p0:len(ms)]=v;C.append(y)
        for j,(m,k) in enumerate(ps):
            if m<=6:
                y=np.zeros(M);y[p0+j]=1;C.append(y)
        # The paid fields are retained exactly if all band pieces are summed.
        # Broad versions give finite routes that remove unresolved short waves.
        K=np.exp(-.5*((g[:,None]-g[None,:])/.055)**2);K/=K.sum(axis=1)[:,None]
        for v in plans:
            raw=v[n0:p0].reshape(len(g),len(ms));sm=K@raw
            for aa in (raw,sm):
                for low,high in ((0,4),(4,12),(12,32)):
                    idx=(ms>=low)&(ms<high)
                    for mask in (g<.55,(g>=.55)&(g<1.23),g>=1.23):
                        q=np.zeros(M);q[n0:p0]=(aa*mask[:,None]*idx[None,:]).ravel()
                        if abs(q).max()>1e-12:C.append(q)
            q=np.zeros(M);q[p0:b.edges[ax+1]]=v[p0:b.edges[ax+1]]
            if abs(q).max()>1e-12:C.append(q)
    C=np.stack(C,axis=1);C/=np.maximum(np.linalg.norm(C,axis=0),1e-14)
    U,s,_=np.linalg.svd(C,full_matrices=False)
    basis=U[:,s>s[0]*4e-5]
    for direction in plans:
        rem=direction-basis@(basis.T@direction)
        rem-=basis@(basis.T@rem)
        if np.linalg.norm(rem)>1e-11*np.linalg.norm(direction):
            basis=np.column_stack((basis,rem/np.linalg.norm(rem)))
    return basis,s
def actual_read(d,b,c,pre,base):
    v,P=prev.evaluate(d,b,c,pre,base,True);return v,P
def fixed_rows(P,d,r,static=()):
    t=d['t'];u=d['u'];g=P['g'];n=len(u);nr=len(t);sh=g.shape[:-1];rows=[]
    def tags(a,k):
        num=min(k,a.size)
        pos=list(np.argpartition(a.ravel(),-num)[-num:])
        it=np.argsort(a.max(axis=1))[-min(36,nr):]
        pos.extend((it*n+a[it].argmax(axis=1)).tolist());return np.unique(pos)
    for sign,slot in ((1,1),(-1,0)):
        f=r*sign*P['eig'][...,slot]
        for loc in tags(f,28):
            i,j=np.unravel_index(loc,sh);v=P['vec'][i,j,:,slot]
            rows.append(('k',int(i),int(j),*map(float,v),float(sign)))
    # Actual shape and phase witnesses of all original declined finite steps.
    for a,b in static:
        i=int(abs(t-a).argmin());j=int(abs(np.angle(np.exp(1j*(u-b)))).argmin())
        for slot,sign in ((1,1.),(0,-1.)):
            v=P['vec'][i,j,:,slot];rows.append(('k',i,j,*map(float,v),sign))
    N=P['N'];x=P['X'];h=r*DOT(N[...,:2],N[...,:2])-DOT(x[...,:2],N[...,:2])
    for loc in tags(h,18):
        i,j=np.unravel_index(loc,sh);rows.append(('h',int(i),int(j)))
    for loc in tags(P['op'],24):
        i,j=np.unravel_index(loc,sh);gm=P['M'][i,j]
        ev,vec=np.linalg.eigh(old.matrix_entries(gm))
        k=int(abs(ev).argmax());v=vec[:,k]/np.sqrt([P['la'][i],P['rad'][i]])
        rows.append(('g',int(i),int(j),*map(float,v),float(np.sign(ev[k]))))
    sch=g[...,0]-g[...,1]**2/g[...,2]
    ii=np.unique(np.r_[np.argsort(P['op'].max(axis=1))[-28:],np.argsort(np.ptp(sch,axis=1))[-24:],
                      np.rint(np.linspace(0,nr-1,18)).astype(int)])
    for i in ii:
        G=old.matrix_entries(g[i]);L=np.linalg.inv(np.linalg.cholesky(G));K=L[:,None]@G[None]@np.swapaxes(L,-1,-2)[:,None]
        z,V=np.linalg.eigh(K);v=z[...,-1];ids=np.argpartition(v.ravel(),-3)[-3:]
        for q in ids:
            j,k=np.unravel_index(q,v.shape);w=L[j].T@V[j,k,:,-1]
            rows.append(('p',int(i),int(j),int(k),*map(float,w)))
    return rows

class Jacobian:
    def __init__(self,d,b,P,H,pole,pk,sl,base):
        self.d=d;self.b=b;self.P=P;self.H=H;self.n=H.shape[1]
        self.pole=pole;self.pk=pk;self.sl=sl;self.base=base;self.cache={};self.rads={};self.angles={}
        for ax,m in enumerate(b.modes):
            pk=np.array([k for k,l in gn.polar_modes(ax)])
            for du in range(3):
                self.angles[ax,du]=(gn.trig(m,b.u,ax,du).T,gn.trig(pk,b.u,ax,du).T)
    def jet(self,i,j):
        key=(i,j)
        if key in self.cache:return self.cache[key]
        # Evaluate local spline support sparsely before multiplying the saved
        # direction matrix. No collocation guess is used for the other jets.
        b=self.b;mats=np.empty((6,3,self.n))
        for ax,ms in enumerate(b.modes):
            start=b.edges[ax];ng=len(b.use);N=len(ms);p0=start+ng*N
            H=self.H[start:p0].reshape(ng,N,self.n);pH=self.H[p0:b.edges[ax+1]]
            for slot,(a,du) in enumerate(gn.JETS):
                key2=(i,ax,a)
                if key2 not in self.rads:
                    rv=b.rb[a][i];ij=np.flatnonzero(rv)
                    bulk=np.einsum('r,rmd->md',rv[ij],H[ij]) if len(ij) else np.zeros((N,self.n))
                    self.rads[key2]=(bulk,np.array([q[a,i] for q in b.pol[ax]])[:,None]*pH)
                bulk,pc=self.rads[key2];v,pv=self.angles[ax,du]
                mats[slot,ax]=v[j]@bulk+pv[j]@pc
        p=self.d['p'][i];P=self.P;N=P['N'][i,j];e=P['e'][i,j];T=P['T'][i,j]
        n=np.cross(mats[2].T/p,T).T+np.cross(e,mats[1].T).T
        dn=(n-N[:,None]*(N@n)[None])/P['area'][i,j]
        dG=np.stack((2*T@mats[1],T@mats[2]/p+e@mats[1],2*e@mats[2]/p))
        jj=P['j'];dB=np.stack([jj[k,i,j]@dn+N@mats[k] for k in (3,4,5)])/np.array([1,p,p*p])[:,None]
        self.cache[key]=(mats,dn,dG,dB);return self.cache[key]
    def polar(self):
        j=self.b.edges[2]+len(self.b.use)*len(self.b.modes[2])+gn.polar_modes(2).index((0,0))
        return self.H[j]
    def pair(self,tag):
        P=self.P;d=self.d;key,i,j,*rest=tag
        if key=='p':
            k,x,y=rest;v=np.array([x*x,2*x*y,y*y]);w=v@P['g'][i,j]
            lam=(v@P['g'][i,k])/w
            der=v@(self.jet(i,k)[2]-lam*self.jet(i,j)[2])/w
            return 'phase',lam-1,der,0.
        if key=='g':
            x,y,sg=rest;v=np.array([x*x,2*x*y,y*y]);D=x*x*P['la'][i]+y*y*P['rad'][i]
            # Each common clock/radius is a variable at this working latitude.
            # Eliminate its derivative using the same fixed 96 material donors.
            if ('mean',i) not in self.cache:
                ids=P['ids'];summ=np.zeros((2,self.b.n));b=self.b
                for ax,ms in enumerate(b.modes):
                    start=b.edges[ax];size=len(b.use)*len(ms)
                    for s0,rr,du,weights in ((0,1,0,2*P['T'][i,ids,ax]),(1,0,1,2*P['e'][i,ids,ax]/d['p'][i])):
                        ang,pa=self.angles[ax,du];angular_sum=weights@ang[ids]/len(ids);pv=weights@pa[ids]/len(ids)
                        summ[s0,start:start+size]=(b.rb[rr][i,:,None]*angular_sum).ravel()
                        summ[s0,start+size:b.edges[ax+1]]=pv*np.array([f[rr,i] for f in b.pol[ax]])
                self.cache['mean',i]=P['mix'][i]*(summ@self.H)
            lam=v@P['g'][i,j]/D
            return 'common',sg*(lam-1),sg*(v@self.jet(i,j)[2]-lam*np.array([x*x,y*y])@self.cache['mean',i])/D,0.
        if key=='k':
            x,y,sg=rest;v=np.array([x*x,2*x*y,y*y]);w=v@P['g'][i,j];cur=v@P['h'][i,j]/w
            vv=v@(self.jet(i,j)[3]-cur*self.jet(i,j)[2])/w
            return 'curvature',sg*cur,sg*vv,sg*cur
        X=P['X'][i,j];N=P['N'][i,j];dx,dn,*_=self.jet(i,j)
        nh=N.copy();nh[2]=0;xh=X.copy();xh[2]=0
        return 'support',-xh@nh,(-nh@dx[0]-xh@dn,2*nh@dn),nh@nh


def cloud(d,pre,P,pole):
    data={**d,'pole':pole};nn=len(d['u']);nr=len(d['t']);pc,no,_=old.cloud(pre,data,P,48,32)
    a=np.unique(np.rint(np.linspace(0,len(pre['t'])-1,17)).astype(int))[:-1];b=np.unique(np.rint(np.linspace(0,nr-1,32)).astype(int))
    sj=np.rint(nn*np.arange(48)/48).astype(int)%nn
    top=[None]*(len(a)*48)+[(int(i),int(j),1.) for i in b for j in sj]
    sites=top+[None if z is None else (*z[:2],-1.) for z in top]+[None]*48+['north','south']
    if len(sites)!=len(pc):raise ValueError('Wrong physical labels in directed chord')
    return pc,no,sites
def chord_tags(d,pre,P,pole):
    x,n,_=cloud(d,pre,P,pole);ij=old.pairs(x,n,54)[0]
    return [('c',int(i),int(j)) for i,j in ij]
def chord(i,j,cloudinfo,J):
    x,n,site=cloudinfo;delta=x[j]-x[i];sq=delta@delta;cos=delta@n[i]
    if sq<1e-23:raise ValueError('coincident physical sites')
    v=2*abs(cos)/sq;pv=2*np.sign(cos)*n[i]/sq-4*abs(cos)*delta/sq**2
    def row(k,y,normal):
        s=site[k]
        if s is None:return 0.
        if isinstance(s,str):return 0. if normal else (1 if s=='north' else -1)*y[2]*J.polar()
        a,b,m=s;q=y*np.array([1.,1.,m]);j,dn,*_=J.jet(a,b)
        return q@(dn if normal else j[0])
    der=row(j,pv,False)-row(i,pv,False)+row(i,2*np.sign(cos)*delta/sq,True)
    return v,der
def trust_fields(delta,d):
    p=d['p'][:,None,None];dp=d['native_dp'][:,None,None];den=np.maximum(p,.12)
    return [delta[0],delta[1],delta[2]/den,delta[3],(delta[4]-(dp/den)*delta[2])/den,
            (delta[5]+p*dp*delta[1])/den**2]
TRUST_LIMITS=(.060,.20,.20,1.25,.75,1.25)
def trust_rows(b,delta,d):
    """Finite candidates for linear inequalities on a Cartesian update."""
    cov=trust_fields(delta,d);lim=TRUST_LIMITS;tags=[]
    for slot,(v,mx) in enumerate(zip(cov,lim,strict=True)):
        z=NORM(v);take=np.unique(np.r_[np.argpartition(z.ravel(),-18)[-18:],
                  np.arange(len(z))[::13]*z.shape[1]+z[::13].argmax(axis=1)])
        for idx in take:
            i,j=np.unravel_index(idx,z.shape)
            if z[i,j]>=.48*mx:tags.append(('u',int(i),int(j),slot,*map(float,v[i,j]/z[i,j]),mx))
    return tags
def trust_row(tag,J):
    _,i,j,slot,x,y,z,mx=tag;mat=J.jet(i,j)[0];p=J.d['p'][i];den=max(p,.12)
    dp=J.d['native_dp'][i]
    ds=(mat[0],mat[1],mat[2]/den,mat[3],(mat[4]-dp*mat[2]/den)/den,(mat[5]+p*dp*mat[1])/den**2)
    return np.array([x,y,z])@ds[slot],mx
def active(tags,P,d,pre,base,b,c,H,vr,r,ball,cache,scl):
    pole,pk,sl=b.pole_with_base(c,base)
    if 'J' not in cache:cache.update(J=Jacobian(d,b,P,H,pole,pk,sl,base),bank=cloud(d,pre,P,pole),br=ball.read(c,384,gradient=True))
    J=cache['J'];bank=cache['bank']
    M=H.shape[1];cats=['common','phase','curvature','chord','support','size']
    # Each category has a separate soft excess; the maximum is also priced.
    # The genuine radius/diameter condition and the trust rows remain visible.
    psize=M+1+len(cats)+1+M
    y=[];h=[];known=set()
    def add(row,rhs):
        y.append(row);h.append(float(rhs))
    def emit(cat,val,der,rd):
        row=np.zeros(psize);row[:M]=der;row[M]=rd;i=cats.index(cat);row[M+1+i]=-scl[i];add(row,-val)
    for tag in tags:
        # Round only the key used for deduplication; keep the actual ray in the row.
        sig=tuple(round(x,8) if isinstance(x,float) else x for x in tag)
        if sig in known:continue
        known.add(sig);name=tag[0]
        if name=='u':
            a,lim=trust_row(tag,J);row=np.zeros(psize);row[:M]=a;add(row,lim);continue
        if name=='c':
            v,der=chord(tag[1],tag[2],bank,J);emit('chord',r*v-1,r*der,v);continue
        cat,val,der,rd=J.pair(tag)
        if cat=='curvature':emit(cat,r*val-1,r*der,rd)
        elif cat=='support':emit(cat,val+r*rd,der[0]+r*der[1],rd)
        else:emit(cat,val,der,rd)
    # The protected physical sites remain fixed as the proposed radius moves.
    # Separate the worst affine profile at the two ends and the current
    # radius. Each nonlinear trial evaluates every available native site.
    for probe in (RLOW,r,RHIGH):
        violation=probe*pre['nh2']-pre['support0']
        i,j=np.unravel_index(violation.argmax(),violation.shape)
        emit('support',r*pre['nh2'][i,j]-pre['support0'][i,j],0.,pre['nh2'][i,j])
    emit('curvature',r*pre['sampled_k']-1,0.,pre['sampled_k'])
    bu,brows=cache['br']
    for ub,der in brows:
        q=der@H
        emit('size',ub-5*r,q,-5)
        # The measured fixed shoulder motivates this trial-radius ceiling.
        # Its focal threshold and the whole free-cap upper bound are distinct.
        row=np.zeros(psize);row[:M]=q;add(row,max(5*RHIGH,bu['free_radius_upper_formula'])-ub)
    # Analytic Cartesian pole rows, independent of regular polar rings.
    def pol(v,r):
        pos,k,s=b.pole_with_base(v,base);common=max(abs(s**2/(s@s/2)-1));phase=(s.max()/s.min())**2-1
        return np.r_[common,phase,r*abs(k)-1.,pos[2]-5*r]
    v0=pol(c,r);jp=np.empty((len(v0),M))
    for j in range(M):
        h0=1e-6;jp[:,j]=(pol(c+h0*H[:,j],r)-pol(c-h0*H[:,j],r))/(2*h0)
    for k,name in enumerate(('common','phase','curvature','curvature','size')):
        rd=(0,0,abs(pk[0]),abs(pk[1]),-5)[k];emit(name,v0[k],jp[k],rd)
    nr=len(cats);top=M+nr+1;abs0=top+1
    for i in range(nr):
        row=np.zeros(psize);row[M+i+1]=1;row[top]=-1;add(row,0.)
    for j in range(M):
        row=np.zeros(psize);row[j]=1;row[abs0+j]=-1;add(row,.0)
        row=row.copy();row[j]=-1;add(row,0.)
    row=np.zeros(psize);row[abs0:]=1;add(row,1.4)
    obj=np.zeros(psize);obj[M+1:top]=[.22,.20,.19,.07,.08,.16];obj[top]=.32;obj[abs0:]=.0008
    bounds=[(-.05,.05)]*M+[(RLOW-r,RHIGH-r)]+[(0,None)]*(nr+1+M)
    res=linprog(obj,A_ub=np.array(y),b_ub=np.array(h),bounds=bounds,method='highs')
    ret=dict(success=bool(res.success),message=res.message,number_rows=len(y),directions=M,distinct_shape_witnesses=len(known),
             sampled_source_radius=r,free_origin_upper=bu['free_radius_upper_formula'])
    if not res.success:return None,0.,ret
    xx=res.x[:M];dr=float(res.x[M]);ret.update(objective=float(res.fun),slacks=dict(zip(cats,map(float,res.x[M+1:top]),strict=True)),
        max_relative_slack=float(res.x[top]),coefficient_l1=float(abs(xx).sum()),radius_change=dr)
    return xx,dr,ret
def actual_score(v,ball,r,scale):
    e=np.array([v['common'],v['phase'],max(0.,r*v['k']-1),max(0.,r/v['normal_ball_radius']-1),
        max(0.,-v['signed_support_min']),max(0.,ball-5*r)])
    y=e/scale
    return float(np.array([.22,.20,.19,.07,.08,.16])@y+.32*y.max()),e
def assess(d,b,c,pre,base,r):
    v,P=prev.evaluate(d,b,c,pre,base,True)
    N=P['N'];X=P['X'];h=DOT(X[...,:2],N[...,:2])-r*DOT(N[...,:2],N[...,:2]);v['signed_support_min']=float(h.min())
    i,j=np.unravel_index(h.argmin(),h.shape);v['support_at']=[float(d['t'][i]),float(d['u'][j])]
    v['free_support_min']=v['signed_support_min']
    ph=pre['support0']-r*pre['nh2'];ip,jp=np.unravel_index(ph.argmin(),ph.shape)
    v['protected_support_at_r']=float(ph[ip,jp]);v['protected_support_at']=[float(pre['t'][ip]),float(pre['u'][jp])]
    if v['protected_support_at_r']<v['free_support_min']:
        v['signed_support_min']=v['protected_support_at_r'];v['support_at']=v['protected_support_at']
    v['protected_focal_at_r']=r*pre['sampled_k']
    v['r_used']=r;v['focal_with_r']=r*v['k'];v['chord_with_r']=r/v['normal_ball_radius']
    return v,P


def main():
    p=argparse.ArgumentParser()
    for k in ('config','parent','normal','envelope','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.monotonic_ns();doc=dict(status='entered',old_GN_or_LSMR=0,old_840_steps=0,old_1824_steps=0,PDE=0,stages=[],held=[])
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic;old.save_json(out/'summary.json',doc)
    save()
    try:
        pre,src,act=prev.read_inputs(a,cfg);d0=src[-1];hold=act['held'][-1]
        z=cfg['envelope'];h=json.loads(old.checked(a.envelope,z['summary']).read_bytes())
        if len(h['stages'])!=6 or h['accepted_count']!=0 or h['state']!=z['state']:raise ValueError('different six actual plans')
        with np.load(old.checked(a.envelope,h['state']),allow_pickle=False) as f:
            c=f['coefficients'].copy()
            if c.size!=1824 or np.any(c) or int(f['max_mode'])!=31:raise ValueError('different zero increment or angular degree')
        steps=[];static=[];receipt=[]
        for i,q in enumerate(h['stages']):
            pp=q['plan']
            if pp!=z['plans'][i]:raise ValueError('different true plan')
            with np.load(old.checked(a.envelope,pp),allow_pickle=False) as f:
                if not np.array_equal(f['source'],c):raise ValueError('plan not based at frozen input')
                steps.append(f['step'].copy())
            data=[dict(f=v['f'],common=v['common'],phase=v['phase'],k=v['k'],support=v['signed_support_min'],
                    where=v['curvature_at'],radius=v['free_ball'],true_chord_at_fixed_r=v['chord_at_fixed_r'])
                  for v in q['actual_trials'] if 'curvature_at' in v]
            static+=list(v['where'] for v in data);receipt.append(dict(index=i,source=pp,stats=data))
        doc['paid_plans']=receipt;save()
        base=cap.Canonical(d0,pre,hold['pole_cartesian_stretches'],hold['pole_shape'])
        knots=cap.Basis(np.array([A]),np.array([0.]),31,False).knots;bk=np.unique(np.r_[knots,cap.T-cap.R,cap.CUT,cap.T])
        # No short spline span is left with only the old nearest training node.
        interior=np.concatenate([a0+(b0-a0)*np.array([.1127,.33,.5,.67,.8873]) for a0,b0 in zip(bk[:-1],bk[1:])])
        t=base.t;md=(t[1:]+t[:-1])/2
        grids=[np.unique(np.r_[t[:-1],interior]),np.unique(np.r_[t[:-1],interior,md[::2]]),
               np.unique(np.r_[t[:-1],interior,md,(2*t[-2]+t[-1])/3])]
        ds=[base.free_data(t,n) for t,n in zip(grids,cfg['settings']['angles'],strict=True)]
        for d in ds:d['native_dp']=base.p.derivative()(d['t'])
        bs=[cap.Basis(d['t'],d['u'],31,False) for d in ds];d=ds[0];b=bs[0];ball=cap.Ball(base,b)
        H,sv=space(b,steps);svprof=[float(np.linalg.norm(v-H@(H.T@v))/np.linalg.norm(v)) for v in steps]
        doc['span']=dict(axes=H.shape[1],source_variables=len(c),relative_projection_error_for_six_paid_vectors=svprof,
                        accepted_singular_minimum=float(sv[sv>sv[0]*4e-5][-1]),protected_source_r_range=[RLOW,RHIGH])
        def persist():
            return old.save_npz(out/'radius-balanced-signed-Cartesian-cut-state.npz',coefficients=c,radius=r,
                  parent=np.array(z['state']['sha256']),span=H,bulk_knots=b.knots,polar_scale=cap.R,mode_max=31)
        bu=ball.read(c,384)['free_radius_upper_formula'];r=min(RHIGH,max(RLOW,bu/5))
        v,P=assess(d,b,c,pre,base,r)
        scl=np.maximum(np.array([v['common'],v['phase'],r*v['k']-1,r/v['normal_ball_radius']-1,-v['signed_support_min'],bu-5*r]),
                     [.025,.04,.042,.025,.012,.012])
        doc['initial']=dict(**prev.compact(v),r=r,free_radius_upper_formula=bu,score=actual_score(v,bu,r,scl)[0])
        doc['state']=persist();save()
        fallback=None
        for stage in range(cfg['settings']['accepted_stages']):
            v,P=assess(d,b,c,pre,base,r);b0=ball.read(c,384)['free_radius_upper_formula'];sc0=actual_score(v,b0,r,scl)[0]
            tags=fixed_rows(P,d,r,static)+chord_tags(d,pre,P,np.array(v['pole']))
            # Seed exact Cartesian trust cuts using the already-paid tangent
            # fields; none of the six old GN equations is solved here.
            for q in steps:
                tags+=trust_rows(b,b.calc(.25*q),d)
            cache={};best=(sc0,None,0.,0.,None);rec=dict(stage=stage,score_before=sc0,radius_before=r,cuts=[])
            doc['stages'].append(rec);save()
            for split in range(cfg['settings']['cut_rounds']):
                x,dr,lp=active(tags,P,d,pre,base,b,c,H,v,r,ball,cache,scl)
                row=dict(cut=split,lp=lp,trial=[]);rec['cuts'].append(row);save()
                if x is None:break
                delta=H@x;row['plan']=old.save_npz(out/f'paid-radius-balanced-plan-{stage}-{split}.npz',start=c,step=delta,radius=r,dr=dr,
                                                    reduced_step=x,paid_source=np.array(z['state']['sha256']))
                unit_max=np.array([NORM(w).max() for w in trust_fields(b.calc(delta),d)])
                row['working_grid_true_max_six_derivative_update']=unit_max.tolist()
                save();extra=[];nonlinearOK=False
                for f in cfg['settings']['fractions']:
                    try:
                        cc=c+f*delta;rr=r+f*dr;v1,Q=assess(d,b,cc,pre,base,rr);bb=ball.read(cc,384)['free_radius_upper_formula']
                        sc,raw=actual_score(v1,bb,rr,scl);small=prev.compact(v1)
                        item=dict(f=f,score=sc,r=rr,free_radius_upper_formula=bb,actual_excess=raw.tolist(),**small,
                                  protected_support_at_r=v1['protected_support_at_r'],free_support_min=v1['free_support_min'],
                                  protected_focal_at_r=v1['protected_focal_at_r'],finite_update_over_trust=(f*unit_max/TRUST_LIMITS).tolist())
                        ok=not v1['duplicate'] and v1['pole'][2]>rr and bb<=max(b0,5*RHIGH)+.00012
                        if ok and sc<best[0]-5e-6:best=(sc,delta.copy(),dr,f,item)
                        if fallback is None or sc<fallback[0]:fallback=(sc,cc.copy(),rr)
                        if f==1. or (not extra and sc<sc0):
                            extra+=fixed_rows(Q,d,rr)+chord_tags(d,pre,Q,np.array(v1['pole']))
                        if f==1.:nonlinearOK=ok and sc<.95*sc0
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:item=dict(f=f,error=repr(exc))
                    row['trial'].append(item);save()
                if nonlinearOK:break
                tags+=extra+trust_rows(b,b.calc(delta),d)
            if best[1] is None:rec['accepted']=0.;save();break
            _,delta,dr,f,it=best;c+=f*delta;r+=f*dr;rec.update(accepted=f,selected=it);doc['state']=persist();save()
        doc['accepted_count']=sum(1 for z0 in doc['stages'] if z0.get('accepted'))
        doc['final_free_ball']=ball.read(c,768,all_rows=True)
        for i,(d,b) in enumerate(zip(ds,bs,strict=True)):
            v,P=assess(d,b,c,pre,base,r);j=P['j'];v['actual_movement']=gn.motion(d,j);v['material_radius']=r
            v['file']=old.save_npz(out/f'whole-radius-cut-closed-position-{i}.npz',t=d['t'],u=d['u'],p=d['p'][None],
                      pole=np.array(v['pole']),pole_shape=np.array(v['pole_shape']),pole_cartesian_stretches=np.array(v['pole_stretch']),
                      clock_squared=P['la'],radius_squared=P['rad']*d['p']**2,X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5])
            doc['held'].append(v);save()
        if fallback is not None and not doc['accepted_count']:
            doc['best_nonzero']=old.save_npz(out/'declined-full-cut-state.npz',coefficients=fallback[1],radius=fallback[2])
        doc['independent_six_jet']=[prev.position_audit(base,c,31,1536,2e-4),prev.position_audit(base,c,31,3072,1e-4)]
        doc['continuous_whole_reach_or_metric_proved']=False;doc['status']='completed actual plan-conditioned free-radius Cartesian cut solve';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
