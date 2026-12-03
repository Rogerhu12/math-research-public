"""Sparse Cartesian Gauss--Newton on the actual 2fa closed cap.

All three position components vary beyond the protected cut. The final polar
disk has regular Cartesian modes, including moving its pole and both horizontal
first and vertical second jets. Every physical row differentiates this position.
No previous fit or Cauchy development is repeated.
"""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BSpline
from scipy.sparse.linalg import lsmr
import r938_separate_the_two_real_axis_peaks_and_take_one_clamped_physical_Hermite_step as old

A=.30131541102249393
TMAX=old.TOTAL
E=TMAX-.10
S=.31
DOT=old.DOT
NORM=old.NORM
JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def smooth3(x):
    y=np.clip(x,0.,1.);active=(x>0)&(x<1)
    return np.stack((old.smooth(y),30*y*y*(1-y)**2*active,60*y*(1-y)*(1-2*y)*active))
def prod(x,y):
    return np.stack((x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]))
def polar(t,k,j):
    r=TMAX-t;h=r*r+S*S;n=k+2*j;z=n/2
    # r^(k+2j) (r²+s²)^(-(k+2j)/2) times the angular harmonic.
    a0=r**n;a1=n*r**max(0,n-1);a2=n*(n-1)*r**max(0,n-2)
    d0=h**(-z);d1=-2*z*r*h**(-z-1);d2=-2*z*h**(-z-1)+4*z*(z+1)*r*r*h**(-z-2)
    q=prod(np.stack((a0,-a1,a2)),np.stack((d0,-d1,d2)))
    w=smooth3((t-(TMAX-.72))/.33);w[1]/=.33;w[2]/=.33**2
    return prod(w,q)
def trig(m,u,ax,b):
    return np.cos(m[:,None]*u+(0 if ax!=1 else -np.pi/2)+b*np.pi/2)*(m.astype(float)**b)[:,None]
def polar_modes(ax):
    return [(k,j) for k in (range(1,10,2) if ax<2 else range(0,11,2)) for j in range(3)]
def levels(mmax):
    inner=np.r_[A,[.317,.333,.352,.377,.405,.436,.470,.505,.545,.595,.65,.71,.78,.87,.96,1.05,1.14,1.23,1.32,1.41,1.50,1.59,1.68,1.76],E]
    if np.any(np.diff(inner)<=0):raise ValueError('Wrong free tail knots')
    knots=np.r_[[A]*3,inner,[E]*3];nb=len(knots)-4;use=np.arange(3,nb-3)
    modes=[np.arange(1,mmax+1,2),np.arange(1,mmax+1,2),np.arange(0,mmax,2)]
    return knots,use,modes
def radials(t,knots,use):
    b=BSpline(knots,np.eye(len(knots)-4),3,extrapolate=False)
    z=np.clip(t,A,E);on=((t>A)&(t<E))[:,None]
    return [b(z,a)[:,use]*on for a in range(3)]

class Basis:
    def __init__(self,t,u,mmax,matrices):
        self.t=np.asarray(t);self.u=np.asarray(u);self.mmax=mmax
        self.knots,self.use,self.modes=levels(mmax);self.rb=radials(t,self.knots,self.use)
        self.pol=[[polar(t,k,j) for k,j in polar_modes(ax)] for ax in range(3)]
        self.count=[len(self.use)*len(m)+len(polar_modes(ax)) for ax,m in enumerate(self.modes)]
        self.edges=np.r_[0,np.cumsum(self.count)];self.n=int(self.edges[-1])
        self.M=None
        if matrices:
            self.M=[]
            for a,b in JETS:
                entry=[]
                for ax,m in enumerate(self.modes):
                    base=sp.kron(sp.csr_matrix(self.rb[a]),sp.csr_matrix(trig(m,u,ax,b).T),format='csr')
                    ps=np.stack([f[a][:,None]*trig(np.array([k]),u,ax,b) for f,(k,j) in zip(self.pol[ax],polar_modes(ax),strict=True)],axis=-1)
                    cols=sp.csr_matrix(ps.reshape(-1,ps.shape[-1]))
                    local=sp.hstack((base,cols),format='csr');nr=local.shape[0]
                    entry.append(sp.hstack((sp.csr_matrix((nr,self.edges[ax])),local,
                                            sp.csr_matrix((nr,self.n-self.edges[ax+1]))),format='csr'))
                self.M.append(entry)
    def calc(self,c):
        out=np.zeros((6,len(self.t),len(self.u),3))
        for ax,m in enumerate(self.modes):
            cc=c[self.edges[ax]:self.edges[ax+1]];split=len(self.use)*len(m)
            cb=cc[:split].reshape(len(self.use),len(m))
            for i,(a,b) in enumerate(JETS):
                out[i,:,:,ax]=self.rb[a]@cb@trig(m,self.u,ax,b)
                for val,f,(k,j) in zip(cc[split:],self.pol[ax],polar_modes(ax),strict=True):
                    out[i,:,:,ax]+=val*f[a][:,None]*trig(np.array([k]),self.u,ax,b)
        return out
    def pole(self,c,original_position,original_shape):
        slope=np.ones(2);zz=original_position[2];cur=np.array(original_shape,dtype=float)
        for ax,m in enumerate(self.modes):
            start=self.edges[ax]+len(self.use)*len(m)
            d=dict(zip(polar_modes(ax),c[start:self.edges[ax+1]],strict=True))
            if ax<2:slope[ax]+=d[1,0]/S
            else:
                zz+=d[0,0]
                cur+=2*np.array([d[0,1]+d[2,0],d[0,1]-d[2,0]])/S**2
        if np.min(slope)<=.25:raise ValueError('Unacceptable or reversed pole Cartesian tangent')
        return np.array([0.,0.,zz]),cur/slope**2,slope

def vecop(matrix,vec):
    # Discrete linearization dot(vector field, derivative of the SAME XYZ).
    return sum(M.multiply(vec[...,j].reshape(-1,1)) for j,M in enumerate(matrix)).tocsr()
def diag(a):return sp.diags(np.ravel(a),format='csr')
def take(mat,ind):return mat.tocsr()[np.asarray(ind,dtype=int)]
def pack(P):return np.stack((P[...,0,0],P[...,0,1],P[...,1,1]),axis=-1)
def form(v):return np.stack((v[...,0]**2,2*v[...,0]*v[...,1],v[...,1]**2),axis=-1)
def combine(mats,weights,sites):
    return sum(take(q,sites).multiply(weights[:,i,None]) for i,q in enumerate(mats)).tocsr()
def jmetric(data,j):
    p=data['p'][:,None,None];T=j[1];e=j[2]/p;g=np.stack((DOT(T,T),DOT(e,T),DOT(e,e)),axis=-1)
    # Exact chosen quadrature on 48 fixed longitudes for the metric design.
    # At the pole the full-circle mean limits to isotropic squared stretch.
    n=len(data['u']);ids=np.arange(0,n,n//48);mix=old.smooth((data['t']-A)/.095)
    la=1+mix*(g[:,ids,0].mean(axis=1)-1);ra=1+mix*(g[:,ids,2].mean(axis=1)-1)
    if min(la.min(),ra.min())<=1e-6:raise ValueError('Degenerate candidate common metric')
    common=g/np.stack((la,np.sqrt(la*ra),ra),axis=-1)[:,None,:]
    M=common-np.array(old.G0);op=(abs(M[...,0]+M[...,2])+np.hypot(M[...,0]-M[...,2],2*M[...,1]))/2
    cr=np.cross(e,T);area=NORM(cr)
    if area.min()<.12:raise ValueError('Nearly singular sampled physical immersion')
    N=cr/area[...,None]
    h=np.stack((DOT(N,j[3]),DOT(N,j[4]/p),DOT(N,j[5]/p**2)),axis=-1)
    L=np.linalg.inv(np.linalg.cholesky(old.matrix_entries(g)))
    k,v=np.linalg.eigh(L@old.matrix_entries(h)@np.swapaxes(L,-1,-2))
    return dict(j=j,X=j[0],T=T,e=e,N=N,area=area,h=h,g=g,M=M,op=op,kp=k[...,1],km=k[...,0],
             k=abs(k).max(axis=-1),eig=k,vec=np.swapaxes(L,-1,-2)@v,la=la,rad=ra,mix=mix,ids=ids)
def summary(data,pre,j,pk,sl):
    P=jmetric(data,j);x=P['X'];N=P['N'];rho2=DOT(N[...,:2],N[...,:2])
    D=2*max(float(NORM(data['pole'])),float(pre['normmax']),float(NORM(x).max()));r=D/10
    R=NORM(x);H=DOT(x[...,:2],N[...,:2])-r*rho2
    vals=old.reading(data,pre,P,True);k=max(vals['actual_k'],float(abs(pk).max()))
    ph,lo,necessary=old.true_pair(P['g']);q=P['g'][...,0]-P['g'][...,1]**2/P['g'][...,2]
    eps=(q.max(axis=1)-q.min(axis=1))/(q.max(axis=1)+q.min(axis=1))
    i,u=np.unravel_index(H.argmin(),H.shape)
    vp=(sl**2).mean();pole_metric=float(max(abs(sl**2/vp-1)))
    vp_phase=float((sl.max()/sl.min())**2-1)
    vals.update(metric=max(float(P['op'].max()),pole_metric,pre['measured_metric']),pole_common_error=pole_metric,
        pole_phase=vp_phase,pole_shape=pk.tolist(),pole_cartesian_stretches=sl.tolist(),common_pole_scale=float(vp),
        actual_k=k,curvature_product=k*r,actual_ordered_phase=max(ph,vp_phase),protected_all_phase_upper=pre['measured_phase'],Schur_eps=float(eps.max()),
        Schur_t=float(data['t'][eps.argmax()]),sampled_support_min=float(H.min()),support_at=[float(data['t'][i]),float(data['u'][u])],
        sampled_nonpositive_support_count=int(np.sum(H<=0)),nonpolar_Nh2_min=float(rho2.min()),
        protected_support_min=float((pre['support0']-r*pre['nh2']).min()),
        max_budget=max(k*r,r/vals['radius']),pole_height_separation=float(2*data['pole'][2]),
        whole_continuous_g_or_reach_certified=False)
    return vals,P

def subset(d,rows):
    return dict(j=d['j'][:,rows],u=d['u'],t=d['t'][rows],p=d['p'][rows],clock=d['clock'][rows],radius=d['radius'][rows],pole=d['pole'])
def trim_prepare(args,cfg):
    w=cfg['normal_parent'];p=cfg['parent']
    h=json.loads(old.checked(args.parent,p['summary']).read_bytes());s=json.loads(old.checked(args.normal,w['summary']).read_bytes())
    if s['state']!=w['state'] or not s['accepted']['nonzero'] or s['accepted']['eta']!=0:raise ValueError('Wrong actual starting geometry or coordinates')
    old.checked(args.normal,w['state']);refs=[q['data'] for q in s['held']]
    if refs!=w['maps']:raise ValueError('Held positions differ from official controls')
    data=[old.original(old.checked(args.normal,x)) for x in refs];pre=old.original(old.checked(args.parent,h['prefix_native_fields']))
    if pre['t'][68]!=A or len(pre['t'])!=75 or any(z['t'][0]!=A or len(z['u'])%48 for z in data):raise ValueError('Different complete cut or longitude layout')
    pre['j']=pre['j'][:,:69]
    for k in ('t','p','radius','clock'):pre[k]=pre[k][:69]
    pp=old.physical(pre,pre['j'],protected=True);pre['sampled_k']=float(pp['k'].max());pre['normmax']=NORM(pre['j'][0]).max()
    pre['measured_metric']=float(pp['op'].max());pre['measured_phase']=2*2.667713731486599e-7/(1.-2.667713731486599e-7)
    pre['nh2']=DOT(pp['N'][...,:2],pp['N'][...,:2]);pre['support0']=DOT(pp['N'][...,:2],pp['X'][...,:2])
    pks=[np.array(z['whole']['pole_shape'],float) for z in h['held']]
    for lev,z in enumerate(data):
        if not np.isclose(max(abs(pks[lev])),s['held'][lev]['pole_k'],rtol=0,atol=1e-13):raise ValueError('Signed initial pole shape does not match new parent')
    return pre,data,pks
def lin(d,c,basis,pre,original_pole,original_shape,reg,trust):
    start=old.TOTAL;delta=basis.calc(c);j=d['j']+delta
    pole,pk,sl=basis.pole(c,original_pole,original_shape);d={**d,'pole':pole}
    P=jmetric(d,j);nr,nu=P['area'].shape;ntot=nr*nu
    M=basis.M
    p=d['p'][:,None,None];T=P['T'];e=P['e'];N=P['N'];g=P['g'];h=P['h']
    D=2*max(pre['normmax'],NORM(P['X']).max(),NORM(pole));r=D/10.
    def dn(a):
        a=a-N*DOT(N,a)[...,None];den=P['area'][...,None]
        return vecop(M[2],np.cross(T,a)/(p*den))+vecop(M[1],np.cross(a,e)/den)
    dG=(2*vecop(M[1],T),vecop(M[1],e)+vecop(M[2],T/p),2*vecop(M[2],e/p))
    dH=(dn(j[3])+vecop(M[3],N),dn(j[4]/p)+vecop(M[4],N/p),
        dn(j[5]/p**2)+vecop(M[5],N/p**2))
    i48=np.arange(0,nu,nu//48);row=np.repeat(np.arange(nr),48);col=(np.arange(nr)[:,None]*nu+i48).ravel()
    R=sp.csr_matrix((np.repeat(P['mix']/48,48),(row,col)),shape=(nr,ntot))
    repeat=sp.csr_matrix((np.ones(ntot),(np.arange(ntot),np.repeat(np.arange(nr),nu))),shape=(ntot,nr))
    la=P['la'];ra=P['rad'];dlogla=repeat@diag(1/la)@R@dG[0];dlogra=repeat@diag(1/ra)@R@dG[2]
    coords=P['M']+np.array(old.G0)
    inv=[1/la,1/np.sqrt(la*ra),1/ra];dl=[dlogla,(dlogla+dlogra)*.5,dlogra]
    dM=[diag(np.repeat(v,nu))@x-diag(coords[...,i])@dl[i] for i,(v,x) in enumerate(zip(inv,dG,strict=True))]
    rows=[];rhs=[];count={}
    def put(name,J,v,weight=1.):
        z=np.asarray(v,dtype=float).ravel()
        if not len(z):return
        f=np.broadcast_to(weight,z.shape).ravel();rows.append(J.multiply(f[:,None]).tocsr())
        rhs.append((-z*f).ravel());count[name]=count.get(name,0)+len(z)
    wt=np.sqrt(np.clip(np.gradient(d['t'])/np.mean(np.gradient(d['t'])),.18,2.5))[:,None]
    nw=wt*(.68+2.3*(P['op']/max(.01,P['op'].max()))**2)
    for i,v in enumerate(dM):put('whole_common',v,P['M'][...,i],(nw*(np.sqrt(2.) if i==1 else 1.)).ravel())
    # Ordered relative changes include all original angles, hence both reflected signs of the mixed entry.
    G=old.matrix_entries(g);Z=np.linalg.inv(np.linalg.cholesky(G));allrows=[]
    for it in range(nr):
        K=Z[it,:,None]@G[it,None]@np.swapaxes(Z[it],-1,-2)[:,None];eig,EV=np.linalg.eigh(K)
        rad=eig[...,-1];ids=np.argpartition(rad.ravel(),-5)[-5:];ii,jj=np.unravel_index(ids,rad.shape)
        for i,k in zip(ii,jj,strict=True):
            a=Z[it,i].T@EV[i,k,:,-1];allrows.append((float(rad[i,k]),it*nu+i,it*nu+k,form(a)))
    allrows.sort(reverse=True,key=lambda q:q[0]);allrows=allrows[:260]
    L=np.array([q[0] for q in allrows]);i0=np.array([q[1] for q in allrows]);i1=np.array([q[2] for q in allrows]);w=np.stack([q[3] for q in allrows])
    put('actual_phase',combine(dG,w,i1)-diag(L)@combine(dG,w,i0),L-1,2.6)
    for k in (0,1):
        cur=P['eig'][...,k].ravel();z=np.flatnonzero(abs(cur)*r>.91)
        if len(z):
            W=form(P['vec'][...,k]).reshape(ntot,3)[z]
            # P['vec'][...,k] is the k-th eigenvector, normalized in the actual g.
            dd=combine(dH,W,z)-diag(cur[z])@combine(dG,W,z)
            put('focal',diag(r*np.sign(cur[z]))@dd,r*abs(cur[z])-.91,1.8)
    X=P['X'];H=DOT(X[...,:2],N[...,:2])-r*DOT(N[...,:2],N[...,:2])
    active=np.flatnonzero(H.ravel()<0.)
    if len(active):
        ax=X-2*r*N;ax=ax.copy();ax[...,2]=0
        nh=N.copy();nh[...,2]=0
        ds=vecop(M[0],nh)+dn(ax);put('horizontal_support',-take(ds,active),-H.ravel()[active],1.6)
    rad=NORM(X);outside=np.flatnonzero(rad.ravel()>1.50)
    if len(outside):put('origin_ball',take(vecop(M[0],X/np.maximum(1e-12,rad)[...,None]),outside),rad.ravel()[outside]-1.50,2.)
    # The old directed chord sample is read for every nonlinear trial; fit
    # the most threatening directed pairs of this same true physical cloud.
    pc,no,variation=old.cloud(pre,d,P,48,32);ii,_,_,_=old.pairs(pc,no,95)
    # Map cloud indices to free (radial,longitude) rows and reflection signs.
    sa=np.unique(np.rint(np.linspace(0,len(pre['t'])-1,17)).astype(int))[:-1]
    sb=np.unique(np.rint(np.linspace(0,nr-1,32)).astype(int));sj=np.rint(nu*np.arange(48)/48).astype(int)%nu
    npr=len(sa)*48;frow=(sb[:,None]*nu+sj).ravel();part=npr+len(frow)
    site=np.r_[np.full(npr,-1),frow,np.full(npr,-1),frow,np.full(48+2,-1)].astype(int)
    if len(site)!=len(pc):raise ArithmeticError('Directed cloud material mismatch')
    flip=np.ones((len(pc),3));flip[part:2*part,2]=-1
    side=(site>=0);nidx=np.maximum(site,0)
    a,b=ii.T;dd=pc[b]-pc[a];sq=DOT(dd,dd);dot=DOT(dd,no[a]);val=2*r*abs(dot)/sq
    good=val>.89;a,b,dd,sq,dot,val=a[good],b[good],dd[good],sq[good],dot[good],val[good]
    if len(a):
        def directX(ind,vec):
            za=vec*flip[ind]*side[ind,None]
            ans=sum(take(M[0][j],nidx[ind]).multiply(za[:,j,None]) for j in range(3)).tocsr()
            # A0, the polar constant vertical column is the only change of
            # pole position. The south pole moves oppositely.
            k=basis.edges[2]+len(basis.use)*len(basis.modes[2])+polar_modes(2).index((0,0))
            coeff=np.where(ind==len(pc)-2,vec[:,2],np.where(ind==len(pc)-1,-vec[:,2],0.))
            return ans+sp.csr_matrix((coeff,(np.arange(len(ind)),np.full(len(ind),k))),shape=(len(ind),basis.n))
        def directN(ind,vec):
            z=nidx[ind];v=vec*flip[ind]*side[ind,None];nn=N.reshape(-1,3)[z]
            v=(v-nn*DOT(nn,v)[:,None])/P['area'].ravel()[z,None]
            a=np.cross(T.reshape(-1,3)[z],v)/np.repeat(d['p'],nu)[z,None]
            b=np.cross(v,e.reshape(-1,3)[z])
            return sum(take(M[2][k],z).multiply(a[:,k,None])+take(M[1][k],z).multiply(b[:,k,None]) for k in range(3))
        cw=2*r*(np.sign(dot)[:,None]*no[a]/sq[:,None]-2*abs(dot)[:,None]*dd/sq[:,None]**2)
        cn=2*r*dd*np.sign(dot)[:,None]/sq[:,None]
        jac=directX(b,cw)-directX(a,cw)+directN(a,cn)
        put('active_true_chord',jac,val-.89,2.)
    # Independent polar signed L and N: common stretch is free; their
    # relative anisotropy, both true curvatures, and height are measured.
    cc=basis.n;ii=np.eye(cc)
    def po(y):
        pos,kp,ss=basis.pole(y,original_pole,original_shape)
        return np.r_[(ss[0]**2-ss[1]**2)/(ss@ss/2),np.maximum(0.,r*abs(kp)-.91),max(0.,pos[2]-1.50)]
    # Only seven columns can influence the second Cartesian jet at the pole.
    cols=[]
    for ax in range(3):
        first=basis.edges[ax]+len(basis.use)*len(basis.modes[ax])
        for k,j in ((1,0),) if ax<2 else ((0,0),(0,1),(2,0)):
            cols.append(first+polar_modes(ax).index((k,j)))
    Jp=np.zeros((4,cc))
    for col in cols:Jp[:,col]=(po(c+1e-6*ii[col])-po(c-1e-6*ii[col]))/(2e-6)
    put('true_pole',sp.csr_matrix(Jp),po(c),6.)
    # Keep both metric residuals strong near their maximum, while treating
    # the bending term as trust on the update, not a penalty on the base.
    for ax in range(3):
        for slot,factor in ((0,.40),(1,.20),(2,.12),(3,.045),(4,.034),(5,.028)):
            w0=wt*(np.ones((1,nu)))
            pp=d['p'][:,None]
            if slot in (2,4):w0=w0/np.maximum(.13,pp)
            if slot==5:w0=w0/np.maximum(.13,pp)**2
            put('update_damping',M[slot][ax],np.zeros(ntot),(reg*factor*w0).ravel())
    jac=sp.vstack(rows,format='csr');b=np.concatenate(rhs)
    norms=np.maximum(np.sqrt(np.asarray(jac.power(2).sum(axis=0)).ravel()),1e-3)
    precon=1/norms;K=jac@sp.diags(precon)
    ans=lsmr(K,b,damp=.005*reg,atol=2e-6,btol=2e-6,maxiter=160)
    raw=precon*ans[0];corr=basis.calc(raw)
    # Component-independent physical trust. The unscaled tangent and all
    # line-search fractions are retained even on a zero accepted step.
    maxmove=float(NORM(corr[0]).max());maxvel=max(float(NORM(corr[1]).max()),float(NORM(corr[2]/p).max()))
    fac=min(1.,trust/max(1e-15,maxmove),.55/max(1e-15,maxvel));out=fac*raw
    return out,dict(lsmr_stop=int(ans[1]),lsmr_iterations=int(ans[2]),residual_norm=float(ans[3]),normal_residual_norm=float(ans[4]),
        model_initial=float(NORM(b)),linear_trial_norm=float(NORM(jac@out-b)),variables=basis.n,rows=len(b),nonzeros=jac.nnz,
        blocks=count,raw_max_position=maxmove,raw_max_velocity=maxvel,trust_scale=fac,regularization=reg)
def short(v):
    return {k:v.get(k) for k in ('metric','actual_ordered_phase','D_sample','actual_k','curvature_product','radius_ratio',
        'max_budget','sampled_support_min','support_at','Schur_eps','Schur_t','pole_shape','pole_cartesian_stretches',
        'pole_common_error','pole_height_separation','duplicate')}
def merit(v,ref):
    vec=np.array([v['metric'],v['actual_ordered_phase'],max(0.,v['max_budget']-1),max(0.,-v['sampled_support_min'])])
    den=np.maximum([ref['metric'],ref['actual_ordered_phase'],ref['max_budget']-1,-ref['sampled_support_min']],[.01,.02,.025,.015])
    y=vec/den
    return float(.80*(np.array([.31,.30,.30,.09])@y)+.20*y.max()+5*max(0.,v['D_sample']-3.10))
def evaluate(d,b,c,pre,original_pole,original_shape):
    pole,pk,sl=b.pole(c,original_pole,original_shape);d={**d,'pole':pole}
    j=d['j']+b.calc(c);summary0,P=summary(d,pre,j,pk,sl)
    return summary0,P,d
def choose_rows(d,P,n):
    nt=len(d['t']);k=min(nt,n);sites=set(np.rint(np.linspace(0,nt-1,k)).astype(int))
    S=P['g'][...,0]-P['g'][...,1]**2/P['g'][...,2]
    val=DOT(P['X'][...,:2],P['N'][...,:2])-.30*DOT(P['N'][...,:2],P['N'][...,:2])
    for peak in [P['op'].max(axis=1),P['k'].max(axis=1),-val.min(axis=1),np.ptp(S,axis=1)]:
        sites.update(np.argsort(peak)[-7:].tolist())
    sites.update(np.flatnonzero((d['t']>TMAX-.026)|(d['t']<A+.012)).tolist())
    return np.array(sorted(sites))
def motion(d,j):
    v=j[0]-d['j'][0];orig=d['j'];u=orig[2];e=u/NORM(u)[...,None];T=orig[1];N=np.cross(e,T);N/=NORM(N)[...,None]
    m=T-e*DOT(T,e)[...,None];m/=NORM(m)[...,None]
    return dict(full=float(NORM(v).max()),normal=float(abs(DOT(v,N)).max()),latitude_crossing=float(abs(DOT(v,m)).max()),
                longitude=float(abs(DOT(v,e)).max()),released_far_tail=float(NORM(v[d['t']>.85]).max()),
                pole_neighborhood=float(NORM(v[d['t']>TMAX-.15]).max()))
def audit(b,c):
    t=np.array([A+.008,.39,.525,.713,1.11,1.457,TMAX-.22,TMAX-.013])
    u=np.array([.051,.37,.88,1.36])
    def ev(s,x):return Basis(s,x,b.mmax,False).calc(c)
    q=ev(t,u);out=[]
    for h in (2e-4,1e-4):
        a=[ev(t+i*h,u)[0] for i in (-2,-1,1,2)];b0=[ev(t,u+i*h)[0] for i in (-2,-1,1,2)]
        def d1(w):return (w[0]-8*w[1]+8*w[2]-w[3])/(12*h)
        def d2(w):return (-w[0]+16*w[1]-30*q[0]+16*w[2]-w[3])/(12*h*h)
        mix=(ev(t+h,u+h)[0]-ev(t+h,u-h)[0]-ev(t-h,u+h)[0]+ev(t-h,u-h)[0])/(4*h*h)
        out.append(dict(step=h,five_max=[float(NORM(a-b).max()) for a,b in zip((d1(a),d1(b0),d2(a),mix,d2(b0)),q[1:],strict=True)]))
    return out
def main():
    ap=argparse.ArgumentParser()
    for key in ('config','parent','normal','out'):ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.monotonic_ns();doc=dict(status='entered',old_fits=0,old_PDE=0,old_126_programs=0,old_12_programs=0,
        protected_source_end=A,protected_original_common_Gram_upper=2.667713731486599e-7,protected_radius=.3005,
        inactive_continuous_seam_correction_measured=False,whole_continuous_Gram_or_reach=False,stages=[],held=[])
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic;old.save_json(out/'summary.json',doc)
    save()
    try:
        pre,ds,pks=trim_prepare(a,cfg);nmax=cfg['settings']['maximum_angular_mode']
        bases=[Basis(d['t'],d['u'],nmax,False) for d in ds]
        mid=ds[1];bm=bases[1];c=np.zeros(bm.n)
        initial,P,_=evaluate(mid,bm,c,pre,mid['pole'],pks[1])
        ref=short(initial);doc.update(initial=ref,variable_count=bm.n,geometry_parent=cfg['normal_parent']['state'])
        def persist():
            return old.save_npz(out/'new-global-Cartesian-polar-state.npz',coefficients=c,bulk_knots=bm.knots,
                  bulk_use=bm.use,maximum_angular_mode=nmax,source_parent=np.array(cfg['normal_parent']['state']['sha256']),
                  polar_scale=S,free_interval=np.array([A,TMAX]),old_signed_pole_shape=pks[1])
        doc['state']=persist();save()
        accepted_nonzero=0;best_rejected=None
        for stage,(reg,trust) in enumerate(zip(cfg['settings']['dampings'],cfg['settings']['physical_trust'],strict=True)):
            z0,P,_=evaluate(mid,bm,c,pre,mid['pole'],pks[1])
            idx=choose_rows(mid,P,cfg['settings']['base_radial_rows'])
            train=subset(mid,idx);trainbasis=Basis(train['t'],train['u'],nmax,True)
            line,info=lin(train,c,trainbasis,pre,mid['pole'],pks[1],reg,trust);del trainbasis
            record=dict(stage=stage,operator=info,base=short(z0),line=[]);doc['stages'].append(record)
            record['plan']=old.save_npz(out/f'global-Cartesian-polar-plan-{stage}.npz',start=c,step=line,radial_index=idx)
            save();basevalue=merit(z0,ref);best=(basevalue,0.)
            for f in (1.,.66,.4,.22,.11,.055):
                try:
                    vv,_,_=evaluate(mid,bm,c+f*line,pre,mid['pole'],pks[1]);score=merit(vv,ref)
                    rec=dict(fraction=f,score=score,**short(vv))
                    if not vv['duplicate'] and vv['pole_height_separation']>vv['D_sample']/5 and vv['D_sample']<3.1:
                        if score<best[0]-2e-7:best=(score,f)
                        if best_rejected is None or score<best_rejected[0]:best_rejected=(score,(c+f*line).copy())
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:rec=dict(fraction=f,failure=str(ex))
                record['line'].append(rec);save()
            record['accepted']=best[1];c+=best[1]*line
            if best[1]:accepted_nonzero+=1
            doc['state']=persist();save()
        doc['accepted_physical_steps']=accepted_nonzero;doc['correction_derivative_audit']=audit(bm,c)
        for i,(d,b,pk) in enumerate(zip(ds,bases,pks,strict=True)):
            v,P,outd=evaluate(d,b,c,pre,d['pole'],pk);j=P['j'];v['true_shape_movement']=motion(d,j)
            v['fixed_left_rim_six_changes']=[float(NORM(y).max()) for y in j[:,0]-d['j'][:,0]]
            v['new_pole_position']=outd['pole'].tolist()
            v['data']=old.save_npz(out/f'global-Cartesian-closed-position-{i}.npz',t=d['t'],u=d['u'],p=d['p'][None],
                pole=outd['pole'],pole_shape=v['pole_shape'],pole_cartesian_stretches=v['pole_cartesian_stretches'],
                X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],clock_squared=P['la'],radius_squared=P['rad']*d['p']**2)
            if accepted_nonzero==0 and best_rejected is not None:
                w,Q,rd=evaluate(d,b,best_rejected[1],pre,d['pole'],pk)
                v['best_nonzero']=short(w);v['nonzero_file']=old.save_npz(out/f'nonzero-global-Cartesian-{i}.npz',t=d['t'],u=d['u'],jets=Q['j'],
                                      pole=rd['pole'],coefficients=best_rejected[1])
            doc['held'].append(v);save()
        doc['status']='completed one global free-pole Cartesian design and the three frozen complete positions';save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
