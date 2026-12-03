"""One physical peak-correction step on the actually frozen Cartesian wide cap.

Read the three complete held positions. Add new compactly supported, reflected
Cartesian Hermite modes, never change the certified prefix or either pole.
The predicted metric, principal-curvature and chord constraints are derivatives
of the actual three-dimensional position. Test every finite line-search point
on the original three held grids with the same coefficients.
"""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

DOT=lambda a,b:np.sum(a*b,axis=-1)
NORM=lambda a:np.linalg.norm(a,axis=-1)
DPLAN=3.
KB=10./DPLAN
R=DPLAN/10.
C=.326517005228893
TOTAL=.30912791102249393+1.62
G0=(1.,0.,1.)

def metadata(path):
    import hashlib
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def save_npz(path,/,**fields):
    tmp=path.with_suffix('.tmp.npz');np.savez_compressed(tmp,**fields);tmp.replace(path)
    return metadata(path)

def save_json(path,doc):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(path)

def checked(folder,ref):
    p=folder/ref['name']
    if metadata(p)!=ref:raise ValueError('Physical parent mismatch: '+str(p))
    return p

def smooth(x):
    a=np.clip(x,0.,1.);return a**3*(10+a*(-15+6*a))

def original(file):
    with np.load(file,allow_pickle=False) as z:
        j=np.stack([z[name] for name in ('X','Xt','Xu','Xtt','Xtu','Xuu')])
        return dict(j=j,t=z['t'].copy(),u=z['u'].copy(),p=z['p'][0].copy(),
                    clock=z['clock_squared'].copy(),radius=z['radius_squared'].copy(),pole=z['pole'].copy())

def physical(data,j,protected=False):
    X,T,U,TT,TU,UU=j;p=data['p'][:,None,None];e=U/p
    E=DOT(T,T);F=DOT(T,e);G=DOT(e,e);n=len(data['u'])
    if not protected and n%48:raise ValueError('Missing the fixed common 48-material quadrature')
    ids=np.arange(n) if protected else np.arange(0,n,n//48)
    b=data['j'];m=smooth((data['t']-C)/.14)*smooth((TOTAL-data['t'])/.18)
    if protected:m=np.zeros_like(m)
    Eold=DOT(b[1],b[1]);Gold=DOT(b[2]/p,b[2]/p)
    la=data['clock']+m*np.mean((E-Eold)[:,ids],axis=1)
    rad=data['radius']/data['p']**2+m*np.mean((G-Gold)[:,ids],axis=1)
    cr=np.cross(e,T);area=NORM(cr)
    if min(la.min(),rad.min(),area.min())<=1e-8:raise ValueError('Lost physical or material rank')
    N=cr/area[:,:,None]
    h=np.stack((DOT(N,TT),DOT(N,TU/p),DOT(N,UU/(p*p))),axis=-1)
    g=np.stack((E,F,G),axis=-1);common=g/np.stack((la,np.sqrt(la*rad),rad),axis=-1)[:,None,:]
    M=common-np.array(G0)
    op=(abs(M[:,:,0]+M[:,:,2])+np.hypot(M[:,:,0]-M[:,:,2],2*M[:,:,1]))/2
    tr=(G*h[:,:,0]-2*F*h[:,:,1]+E*h[:,:,2])/area**2
    det=(h[:,:,0]*h[:,:,2]-h[:,:,1]**2)/area**2
    kp=tr/2+np.sqrt(np.maximum(0,tr**2/4-det));km=tr-kp
    return dict(j=j,X=X,T=T,e=e,N=N,area=area,h=h,g=g,M=M,op=op,la=la,rad=rad,
                kp=kp,km=km,k=np.maximum(abs(kp),abs(km)),mix=m,ids=ids)

def bulk(d,q):
    return .5*(d[...,0]+d[...,2])+.5*(d[...,0]-d[...,2])*np.cos(2*q)+d[...,1]*np.sin(2*q)

def true_pair(g):
    E,F,G=np.moveaxis(g,-1,0);q=E-F*F/G
    if q.min()<=0:raise ValueError('The actual starting first form is singular')
    ans=(-1.,None);rat=0.
    for row in range(len(E)):
        a,b,c=E[row],F[row],G[row];h=b/c;k=q[row]
        dE=a[None,:]-a[:,None];dF=b[None,:]-b[:,None];dG=c[None,:]-c[:,None]
        A=(dE-2*h[:,None]*dF+h[:,None]**2*dG)/k[:,None]
        B=(dF-h[:,None]*dG)/np.sqrt(k*c)[:,None];H=dG/c[:,None]
        gap=np.hypot(A-H,2*B)
        v=(abs(A+H)+gap)/2
        ratio=1+(A+H+gap)/2;rat=max(rat,float(ratio.max()))
        i,j=np.unravel_index(v.argmax(),v.shape)
        if v[i,j]>ans[0]:ans=(float(v[i,j]),[int(row),int(i),int(j)])
    return ans[0],ans[1],(rat-1)/(rat+1)

def matrix_entries(d):
    a,b,c=np.moveaxis(d,-1,0)
    return np.stack((np.stack((a,b),axis=-1),np.stack((b,c),axis=-1)),axis=-2)

def witness(data,P,i,j):
    h=P['h'][i,j];g=P['g'][i,j]
    L=np.linalg.cholesky(matrix_entries(g));Z=np.linalg.inv(L)
    eig,Q=np.linalg.eigh(Z@matrix_entries(h)@Z.T);vec=(Z.T@Q).T
    return dict(index=[int(i),int(j)],t=float(data['t'][i]),u=float(data['u'][j]),g=g.tolist(),II=h.tolist(),
          common_residual=P['M'][i,j].tolist(),curvatures=eig.tolist(),g_unit_material_directions=vec.tolist(),
          signed_radial_curvature=float(h[0]/g[0]),signed_longitudinal_curvature=float(h[2]/g[2]),
          true_normal=P['N'][i,j].tolist(),XYZ=P['X'][i,j].tolist())

def spatial_gates(P,r):
    X,T,U,TT,TU,UU=P['j'];N=P['N'];w=NORM(np.cross(U,T))
    def wd(v):return (v-N*DOT(v,N)[:,:,None])/w[:,:,None]
    Nu=wd(np.cross(UU,T)+np.cross(U,TU));Nt=wd(np.cross(TU,T)+np.cross(U,TT))
    def bracket(a,b):return a[:,:,0]*b[:,:,1]-a[:,:,1]*b[:,:,0]
    def triple(a,b):return DOT(np.cross(a,b),N)
    def mini(a,b,c=0.):
        low=np.minimum(a-r*b+r*r*c,a+r*b+r*r*c)
        if isinstance(c,np.ndarray):
            convex=(c>0)&(abs(b)<2*r*c);den=np.where(convex,c,1.)
            low=np.minimum(low,np.where(convex,a-b*b/(4*den),np.inf))
        return low
    bank=[mini(bracket(X,U),bracket(N,U)+bracket(X,Nu),bracket(N,Nu)),
          mini(DOT(N[:,:,:2],X[:,:,:2]),DOT(N[:,:,:2],N[:,:,:2])),
          mini(bracket(N,U),bracket(N,Nu)),mini(triple(U,T),triple(Nu,T)+triple(U,Nt),triple(Nu,Nt))]
    return [dict(minimum=float(a.min()),index=list(map(int,np.unravel_index(a.argmin(),a.shape))),
                 negative_or_zero=int(np.sum(a<=0))) for a in bank]

def quarter(u):
    return abs((u+np.pi/2)%np.pi-np.pi/2)

def features(data,P):
    bank=[]
    # Use formerly unpaid physical sites. Collapse exact mirrors and avoid
    # picking the same angular-radial neighborhood repeatedly.
    for kind,score in [('curvature',P['k']),('metric',P['op'])]:
        used=[]
        for z in np.argsort(score,axis=None)[::-1]:
            i,j=np.unravel_index(z,score.shape);t=float(data['t'][i]);u=float(quarter(data['u'][j]))
            if t-C<.006 or TOTAL-t<.025 or any(abs(t-v)<.065 and abs(u-w)<.30 for v,w in used):continue
            used.append((t,u));a=int(np.argmin(abs(data['u']-u)))
            n=P['N'][i,a].copy();tang=P['T'][i,a].copy();tang/=NORM(tang);circ=P['e'][i,a].copy();circ/=NORM(circ)
            left=min(t-C,.21);right=min(TOTAL-t,.25)
            if kind=='curvature':
                choices=[(2,0,n,1.5),(1,1,n,.85),(0,2,n,.85),(0,0,n,.008),(1,0,tang,.06)]
            else:
                choices=[(1,0,tang,.12),(0,1,circ,.085),(1,0,circ,.075),(0,1,tang,.075),
                         (0,0,n,.011),(2,0,n,.45),(0,0,tang,.015)]
            for i0,j0,v,scale in choices:
                bank.append(dict(t=t,u=u,radial_degree=i0,angular_degree=j0,v=v.tolist(),scale=scale,
                         left=left,right=right,width=.45 if kind=='metric' else .33,kind=kind))
            if len(used)>=5:break
    return bank

def bump(x,left,right,j):
    # (1-y^4)^3 has three vanishing derivatives at the center. Therefore
    # unequal left/right widths still give one C2 function with the specified
    # value, slope or curvature jet at zero.
    w=np.where(x<0,left,right);a=x/w;live=abs(a)<1
    a=np.clip(a,-1,1);q=1-a**4;v=q**3
    v1=-12*a**3*q**2/w;v2=(-36*a**2*q**2+96*a**6*q)/(w*w)
    if j==0:z,z1,z2=np.ones_like(x),np.zeros_like(x),np.zeros_like(x)
    elif j==1:z,z1,z2=x,np.ones_like(x),np.zeros_like(x)
    else:z,z1,z2=x*x/2,x,np.ones_like(x)
    return [np.where(live,a,0.) for a in (v*z,v1*z+v*z1,v2*z+2*v1*z1+v*z2)]

def mode(t,u,x):
    c=x['u'];j=x['angular_degree'];v=np.asarray(x['v']);W=x['width']
    r=bump(t-x['t'],x['left'],x['right'],x['radial_degree'])
    angular=np.zeros((3,len(u),3))
    for s,add,reflect in [(1.,0.,[1,1,1]),(-1.,0.,[1,-1,1]),(1.,np.pi,[-1,-1,1]),(-1.,np.pi,[-1,1,1])]:
        delta=(s*(u-add)-c+np.pi)%(2*np.pi)-np.pi
        raw=bump(delta,W,W,j)
        for k in range(3):
            angular[k]+=raw[k][:,None]*s**k*(v*np.asarray(reflect))[None,:]
    # Coincident reflected copies at a symmetry axis contribute twice.
    amp=x['scale']/(2 if min(abs(c),abs(c-np.pi/2))<1e-11 else 1)
    return np.stack([amp*r[a][:,None,None]*angular[b][None] for a,b in
                    ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])

def add(data,modes,c):
    j=data['j'].copy()
    for v,x in zip(c,modes,strict=True):
        if v:j+=v*mode(data['t'],data['u'],x)
    return j
def cloud(prefix,data,P,nang,nrow):
    a=np.unique(np.rint(np.linspace(0,len(prefix['t'])-1,17)).astype(int))[:-1]
    b=np.unique(np.rint(np.linspace(0,len(data['t'])-1,nrow)).astype(int))
    def labels(n):return np.rint(n*np.arange(nang)/nang).astype(int)%n
    pi=labels(len(prefix['u']));fi=labels(len(data['u']))
    ij=np.ix_(a,pi);fi2=np.ix_(b,fi)
    old=prefix['j'];base=old[0][ij];cross=np.cross(old[2][ij],old[1][ij])
    norm=cross/NORM(cross)[:,:,None]
    base=base.reshape(-1,3);norm=norm.reshape(-1,3)
    add=P['X'][fi2].reshape(-1,3);nor=P['N'][fi2].reshape(-1,3)
    start=np.r_[base,add];N=np.r_[norm,nor];flip=np.array([1.,1.,-1.])
    waist=old[0,0,pi].copy();waist[:,2]=0.
    wn=np.cross(old[2,0,pi],np.array([0.,0.,1.]));wn/=NORM(wn)[:,None]
    pts=np.vstack((start,start*flip,waist,data['pole'],data['pole']*flip))
    normals=np.vstack((N,N*flip,wn,[0.,0.,1.],[0.,0.,-1.]))
    def variations(dx,dn):
        xx=np.vstack([np.zeros_like(base),dx[fi2].reshape(-1,3)])
        nn=np.vstack([np.zeros_like(norm),dn[fi2].reshape(-1,3)])
        zz=np.zeros((len(waist)+2,3))
        return np.vstack([xx,xx*flip,zz]),np.vstack([nn,nn*flip,zz])
    return pts,normals,variations

def pairs(pts,N,keep):
    winners=[];winner=-np.inf;pair=None;duplicate=False
    for i in range(0,len(pts),98):
        delta=pts[None]-pts[i:i+98,None];sq=DOT(delta,delta)
        val=2*abs(np.einsum('ijk,ik->ij',delta,N[i:i+98]))/np.maximum(sq,1e-30)
        jj=np.arange(len(delta));sq[jj,jj+i]=1.;val[jj,jj+i]=-np.inf
        duplicate |= bool(np.any(sq<1e-26))
        js=np.argmax(val,axis=1)
        winners.extend((float(val[k,j]),int(i+k),int(j)) for k,j in enumerate(js))
        wi,wj=np.unravel_index(val.argmax(),val.shape)
        if val[wi,wj]>winner:winner=float(val[wi,wj]);pair=[int(i+wi),int(wj)]
    return np.array([v[1:] for v in sorted(winners,reverse=True)[:keep]],int),1./winner,pair,duplicate

def physical_deriv(data,P,jet):
    dx,dt,du,dtt,dtu,duu=jet;p=data['p'][:,None,None];de=du/p
    dE=2*DOT(P['T'],dt);dG=2*DOT(P['e'],de);dF=DOT(dt,P['e'])+DOT(P['T'],de)
    dg=np.stack((dE,dF,dG),axis=-1)
    dcr=np.cross(de,P['T'])+np.cross(P['e'],dt)
    N=P['N'];dn=(dcr-N*DOT(dcr,N)[:,:,None])/P['area'][:,:,None]
    j=P['j'];dh=np.stack((DOT(dn,j[3])+DOT(N,dtt),
              DOT(dn,j[4]/p)+DOT(N,dtu/p),DOT(dn,j[5]/(p*p))+DOT(N,duu/(p*p))),axis=-1)
    dA=P['mix']*np.mean(dE[:,P['ids']],axis=1);dH=P['mix']*np.mean(dG[:,P['ids']],axis=1)
    ea=P['la'];ha=P['rad']
    diag=np.stack((ea,np.sqrt(ea*ha),ha),axis=-1)[:,None,:]
    dlog=np.stack((dA/ea,(dA/ea+dH/ha)/2,dH/ha),axis=-1)[:,None,:]
    dM=dg/diag-(P['M']+np.array(G0))*dlog
    return dx,dn,dM,dh,dg

def picks(z,angle,limit=320):
    a=np.argsort(z,axis=None)[-min(limit,z.size):]
    covered=(np.arange(z.shape[0])[::5,None]*z.shape[1]+np.arange(z.shape[1])[None,::5]).ravel()
    ij=np.unravel_index(np.unique(np.r_[a,covered]),z.shape)
    return ij,angle[ij],z[ij]

def linproblem(data,pre,P,modes):
    M=P['M'];g=P['g'];h=P['h']
    pc,nn,to_cloud=cloud(pre,data,P,32,26)
    ab,rad,close,dup=pairs(pc,nn,270)
    a,b=ab.T;d=pc[b]-pc[a];dd=DOT(d,d);q=DOT(d,nn[a])
    if min(dd)<1e-22 or dup:raise ValueError('Duplicate physical cloud labels in tangent problem')
    c0=.2*DPLAN*abs(q)/dd-1.
    pieces=[];kind=[];ranges=[]
    for idx,sign in [('metric',1.),('metric',-1.),('curvature',1.),('curvature',-1.)]:
        A=sign*M if idx=='metric' else sign*h-KB*g
        angle=np.arctan2(2*A[:,:,1],A[:,:,0]-A[:,:,2])/2
        value=bulk(A,angle)
        ij,alpha,vals=picks(value,angle)
        pieces.append((idx,sign,ij,alpha,vals));kind.append(idx);ranges.append(vals)
        # Also test the independent perpendicular Rayleigh direction at the
        # active sites; both current generalized metrics are true positions.
        alpha2=alpha+np.pi/2
        pieces.append((idx,sign,ij,alpha2,bulk(A[ij],alpha2)));kind.append(idx);ranges.append(pieces[-1][4])
    kinds=list(kind)+['chord','radius']
    vals=ranges+[c0,NORM(pc)-DPLAN/2]
    vmax={k:max(0.,max(float(x.max()) for x,n in zip(vals,kinds,strict=True) if n==k)) for k in set(kinds)}
    starts=np.concatenate(vals)
    scales=np.concatenate([np.full(len(x),vmax[k]) for x,k in zip(vals,kinds,strict=True)])
    if vmax['metric']<=0:raise ValueError('Metric tangent step has no positive target')
    cols=[]
    for v in modes:
        W=mode(data['t'],data['u'],v);dx,dn,dM,dh,dg=physical_deriv(data,P,W)
        z=[bulk((sign*dM if key=='metric' else sign*dh-KB*dg)[ij],angle) for key,sign,ij,angle,base in pieces]
        xp,np_=to_cloud(dx,dn);ddx=xp[b]-xp[a]
        dq=DOT(ddx,nn[a])+DOT(d,np_[a])
        z.append(.2*DPLAN*(np.sign(q)*dq/dd-2*abs(q)*DOT(d,ddx)/dd**2))
        z.append(DOT(pc,xp)/np.maximum(NORM(pc),1e-9))
        cols.append(np.concatenate(z))
    J=np.column_stack(cols);Jfull=np.column_stack([J,scales])
    # Each category must reduce its current positive violation by the same
    # fraction; constraints already feasible keep their zero upper bound.
    target=scales-starts;n=len(modes)
    res=linprog(np.r_[np.zeros(n),-1.],A_ub=Jfull,b_ub=target,
                bounds=[(-1.,1.)]*n+[(0.,1.)],method='highs')
    if not res.success:
        raise ArithmeticError('Finite physical minimax LP: '+str(res.message))
    rho=float(res.x[-1])
    # With rho frozen, minimize the sum of absolute control amplitudes; the
    # zero radiation outside the prescribed supports is kept algebraically.
    A=np.c_[J,np.zeros_like(J)];I=np.eye(n);upper=np.block([[I,-I],[-I,-I]])
    rr=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=np.r_[A,upper],
               b_ub=np.r_[target-scales*max(0.,rho*(1-1e-7)),np.zeros(2*n)],
               bounds=[(-1,1)]*n+[(0,1)]*n,method='highs')
    c=rr.x[:n] if rr.success else res.x[:-1]
    boundaries=np.cumsum([0]+[len(x) for x in vals]);dual={}
    for i,key in enumerate(kinds):
        w=-res.ineqlin.marginals[boundaries[i]:boundaries[i+1]]
        dual[key]=dual.get(key,0.)+float(sum(w))
    return c,dict(optimal_fraction=rho,category_baseline=vmax,rows=len(starts),columns=n,dual_total_by_category=dual,
             closest_sample_pair=close,original_sample_chord_radius=rad,normalized_peak_linear_excess=float(np.max(starts+J@c-scales*(1-max(0.,rho*(1-1e-7))))),
             nonzero_controls=int(np.sum(abs(c)>1e-12)),effective_columns=int(np.sum(abs(J).max(axis=0)>1e-11)),
             min_L1_stage=bool(rr.success)),dict(J=J,original_rows=starts,common_budget=scales,coef=c)

def reading(data,pre,P,deep):
    pc,N,_=cloud(pre,data,P,48 if deep else 32,32 if deep else 26)
    _,rr,ij,dup=pairs(pc,N,1)
    D=2*max(float(NORM(data['pole'])),float(NORM(pre['j'][0]).max()),float(NORM(P['X']).max()))
    k=max(float(P['k'].max()),pre['sampled_k'])
    i,j=np.unravel_index(P['k'].argmax(),P['k'].shape)
    im,jm=np.unravel_index(P['op'].argmax(),P['op'].shape)
    out=dict(metric=float(P['op'].max()),actual_k=k,D_sample=D,curvature_product=k*D/10.,
             radius_ratio=rr/D,radius=rr,pair=ij,duplicate=dup,
             metric_witness=witness(data,P,im,jm),curvature_witness=witness(data,P,i,j))
    z,loc,lb=true_pair(P['g']);out.update(all_ordered_phase=z,phase_index=loc,necessary_common_lower=lb)
    if deep:out.update(continuous_global_reach=False,polynomial_gates=spatial_gates(P,D/10))
    return out

def gate(ref,d):
    return bool(d['metric']<=ref['metric']+1e-9 and d['all_ordered_phase']<=ref['all_ordered_phase']+1e-9 and d['D_sample']<=max(DPLAN,ref['D_sample'])+1e-9
             and d['curvature_product']<=max(1.,ref['curvature_product'])+1e-9
             and d['radius_ratio']+1e-9>=min(.1,ref['radius_ratio']) and not d['duplicate'])
def main():
    ap=argparse.ArgumentParser()
    for name in ('config','parent','out'):ap.add_argument('--'+name,type=Path,required=True)
    arg=ap.parse_args();out=arg.out;out.mkdir(exist_ok=True,parents=True);cfg=json.loads(arg.config.read_bytes())
    tic=time.monotonic_ns();doc=dict(status='entered',old_fits=0,old_PDE=0,old_position_evaluations=0,
                                 finite_step_type='one new local physical Hermite minimax LP',baselines=[],held=[])
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic;save_json(out/'summary.json',doc)
    save()
    try:
        par=cfg['parent'];receipt=checked(arg.parent,par['summary']);hist=json.loads(receipt.read_bytes())
        if hist['status']!='completed the fixed-prefix Cartesian whole-map experiment' or len(hist['fit'])!=2 or len(hist['held'])!=3:
            raise ValueError('Only the official complete fixed-prefix physical field is accepted')
        last=checked(arg.parent,par['frozen'])
        if hist['frozen']!=par['frozen'] or hist['source_identity']['definition']['sha256']!=par['moment_sha256']:
            raise ValueError('Changed static material or frozen state')
        pre=original(checked(arg.parent,hist['prefix_native_fields']))
        frozen_pre=physical(pre,pre['j'],protected=True)
        pre['sampled_k']=float(frozen_pre['k'].max())
        doc['protected_reading']=dict(sampled_Gram=float(frozen_pre['op'].max()),actual_k=pre['sampled_k'],
            rectangular_normal_gates_at_point_three=spatial_gates(frozen_pre,.30))
        layouts=[]
        for h,meta in zip(hist['held'],par['maps'],strict=True):
            if h['free_data']!=meta:raise ValueError('Different held cap')
            d=original(checked(arg.parent,meta))
            if d['t'][0]!=C or not np.array_equal(d['u'],2*np.pi*np.arange(len(d['u']))/len(d['u'])):
                # The original labels are multiples built via a larger material
                # grid, so permit only a few ulps in their angular representation.
                if d['t'][0]!=C or np.max(abs(d['u']-2*np.pi*np.arange(len(d['u']))/len(d['u'])))>3e-15:
                    raise ValueError('Different angular or radial registration')
            p=physical(d,d['j']);b=reading(d,pre,p,True)
            if abs(b['metric']-h['whole']['common_metric'])>5e-10 or abs(b['actual_k']-h['whole']['k'])>5e-7:
                raise ValueError('Current physical Gram or curvature does not reproduce the received state')
            if abs(b['all_ordered_phase']-h['phase']['all_pairs_max'])>5e-10:
                raise ValueError('Current true pair does not reproduce the received phase defect')
            doc['baselines'].append(b);layouts.append(d);save()
        data=layouts[1];P=physical(data,data['j']);m=features(data,P);doc['modes']=m
        test=[]
        for v in (m[0],m[-2]):
            W=mode(data['t'],data['u'],v);h=2e-6
            lo=physical(data,data['j']-h*W);hi=physical(data,data['j']+h*W)
            _,dn,dm,dh,dg=physical_deriv(data,P,W);row={}
            for k,z in [('N',dn),('M',dm),('h',dh),('g',dg)]:
                a=(hi[k]-lo[k])/(2*h)
                row[k]=float(abs(a-z).max()/max(1.,abs(z).max()))
            test.append(row)
        doc['central_physical_Jacobian_check']=test;save()
        coef,lp,linear=linproblem(data,pre,P,m)
        doc['LP']=lp;doc['LP_data']=save_npz(out/'actual-physical-tangent-plan.npz',**linear);save()
        base=reading(data,pre,P,False);line=[]
        for frac in (1.,.5,.25,.125,.0625,.03125,0.):
            q=physical(data,add(data,m,frac*coef))
            r=reading(data,pre,q,False);line.append(dict(fraction=frac,reading=r,relative_gates=gate(base,r)))
        good=[r for r in line if r['relative_gates']]
        chosen=min(good,key=lambda a:a['reading']['metric']) if good else line[-1]
        chosen_c=coef*chosen['fraction']
        doc['line']=line;doc['chosen_fraction']=chosen['fraction']
        doc['frozen_increment']=save_npz(out/'frozen-local-Hermite-physical-increment.npz',coefficients=chosen_c,
             parent_sha256=np.array(par['frozen']['sha256']),mode_json=np.array(json.dumps(m,sort_keys=True)))
        save()
        for i,d in enumerate(layouts):
            j=add(d,m,chosen_c);q=physical(d,j);res=reading(d,pre,q,True)
            base=doc['baselines'][i]
            res['relative_to_same_frozen_layout']=gate(base,res)
            res['phase_nonincreasing']=bool(res['all_ordered_phase']<=base['all_ordered_phase']+1e-9)
            res['data']=save_npz(out/f'held-local-cap-{i}.npz',t=d['t'],u=d['u'],p=d['p'][None],
                   X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],pole=d['pole'],
                   clock_squared=q['la'],radius_squared=d['p']**2*q['rad'])
            doc['held'].append(res);save()
        doc['status']='completed the frozen cap curvature decomposition and one new local minimax step'
        doc['global_exact_or_thick_solution']=False;save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
