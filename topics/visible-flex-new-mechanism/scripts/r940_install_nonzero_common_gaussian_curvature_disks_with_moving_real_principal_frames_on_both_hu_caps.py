"""Give both actual Hu caps shared curved disks with freely moving principal directions."""
import json
from pathlib import Path
from fractions import Fraction as Fr
import sys

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import hyp0f1

import r940_choose_one_clamped_material_profile_for_every_hu_time_by_its_exact_velocity_and_acceleration_windows as trans

rolled,plane,avg,reg=trans.rolled,trans.plane,trans.avg,trans.REG
quad={}


def restore(c,folder,make):
    shape,orbit,old,disks=rolled.restore(c,folder,make)
    curve=json.loads(next(folder.rglob('curved-developable-hu-cores-on-the-whole-changed-initial-and-terminal-spheres.json')).read_text())
    rep=json.loads(next(folder.rglob('one-common-time-independent-hu-transition-profile-with-exact-focal-acceleration-windows.json')).read_text())
    rows=[q for q in rep['independent'] if q['sections'] and q['sections'][0]['t']==0. and q['sections'][-1]['t']==1.]
    def price(q):
        g,f,d,a=(max(v[k] for v in q['sections']) for k in ('gram','focal','ordinary','rim'))
        return max(g/2.4,f/3.6,d/3.6,a/1.1),g+(f+d+a)*.03
    row=min(rows,key=price)
    if not np.array_equal(curve['plane_parent'],old['coefficients']):raise ArithmeticError('wrong retained plane parent')
    def actual(r,nu,density,t):
        z=shape(r,nu,density,t);out=z.copy();cart=avg.repair.cartesian(r,nu)
        for j,(s,m) in enumerate(zip(disks,curve['profiles'])):
            ix,Z,D,S,phi=trans.prepare(z,r,nu,cart,s,m,t)
            out[:,ix]=trans.change(Z,D,S,*(phi@np.array(row['controls'][j])))
        return out
    return actual,orbit,disks,row


def multiply(x,y):
    z=x*y[0]+y*x[0];z[0]=x[0]*y[0]
    for i,(a,b) in enumerate(((1,1),(1,2),(2,2))):z[3+i]+=x[a]*y[b]+x[b]*y[a]
    return z


def apply(x,val,d1,d2):
    z=x*d1;z[0]=val
    for i,(a,b) in enumerate(((1,1),(1,2),(2,2))):z[3+i]+=d2*x[a]*x[b]
    return z


def C_S(w,K,c):
    z=-K*w[0]/4;d=-K/4
    return apply(w,hyp0f1(c,z),d*hyp0f1(c+1,z)/c,d*d*hyp0f1(c+2,z)/(c*(c+1)))


def fermi(u,v,K):
    w=multiply(u,u)+multiply(v,v);C=C_S(w,K,.5);S=C_S(w,K,1.5);k=np.sqrt(abs(K))
    a=multiply(S,u);q=a[0];den=1-K*q*q
    if np.min(den)<=0:raise ArithmeticError('outside Fermi latitude branch')
    U=apply(a,(np.arcsin(k*q) if K>0 else np.arcsinh(k*q))/k,1/np.sqrt(den),K*q/den**1.5)
    ci=apply(C,1/C[0],-1/C[0]**2,2/C[0]**3)
    b=multiply(multiply(S,v),ci);q=b[0];den=1+K*q*q
    if np.min(den)<=0:raise ArithmeticError('outside Fermi longitude branch')
    V=apply(b,(np.arctan(k*q) if K>0 else np.arctanh(k*q))/k,1/den,-2*K*q/den**2)
    return U,V


def Cvalues(x,K):
    k=np.sqrt(abs(K))
    if K>0:return np.cos(k*x),-k*np.sin(k*x)
    return np.cosh(k*x),k*np.sinh(k*x)


def axial_integral(u,K,lam):
    old=None
    for order in (24,48,96,192):
        if order not in quad:
            a,b=np.polynomial.legendre.leggauss(order);quad[order]=((a+1)/2,b/2)
        x,w=quad[order];_,fp=Cvalues(u[:,None]*x,K);sq=1-(lam*fp)**2
        if np.min(sq)<=0:raise ArithmeticError('axial speed vanished')
        current=u*(np.sqrt(sq)@w)
        if old is not None and np.max(abs(current-old))<4e-13:return current
        old=current
    raise ArithmeticError('unresolved axial integral')


def field(z,r,nu,cart,site,model,t):
    H=np.array(site['H']);width=site['width'];rc=site['radius']
    a=round(nu*site['angular_fraction']);j=int(avg.true_indices(r,np.array([rc]))[0])*nu+a%nu
    T=plane.frame(z,j,r,nu);Q=np.linalg.solve(plane.root(T@T.T),T);n=np.cross(Q[0],Q[1])
    K=model['K'];sig=model['normal_sign'];times=model['times']
    theta=np.interp(t,times,model['angle']);d=np.array([np.cos(theta),np.sin(theta)]);ortho=np.array([d[1],-d[0]])
    lam=1/np.interp(t,times,model['parallel_curvature_at_center'])
    p=cart[0]-site['center'];ix=np.flatnonzero(np.sum(p*p,axis=1)<width**2)
    mat=cart[:,ix].copy();mat[0]=p[ix];F=mat@plane.root(H)
    U,V=fermi(F@ortho,F@d,K);f,fp=Cvalues(U[0],K);fj=apply(U,f,fp,-K*f);q=V/lam
    sn=apply(q,np.sin(q[0]),np.cos(q[0]),-np.sin(q[0]));cs=apply(q,np.cos(q[0]),-np.sin(q[0]),-np.cos(q[0]))
    speed=np.sqrt(1-(lam*fp)**2)
    height=apply(U,axial_integral(U[0],K,lam),speed,lam**2*fp*K*f/speed)
    along=lam*multiply(fj,sn);normal=-lam*multiply(fj,cs);normal[0]+=lam
    raw=height[:,:,None]*(ortho@Q)+along[:,:,None]*(d@Q)+sig*normal[:,:,None]*n
    cap=1.34999-width*np.sqrt(np.trace(H));center=z[0,j]*min(1.,cap/max(np.linalg.norm(z[0,j]),1e-30));raw[0]+=center
    m=cart[:,ix];s=2*np.einsum('jpd,pd->jp',m,p[ix])/width**2;s[0]=np.sum(p[ix]*p[ix],axis=1)/width**2
    for i,(a,b) in enumerate(((1,1),(1,2),(2,2))):s[i+3]+=2*np.sum(m[a]*m[b],axis=1)/width**2
    # Independently evaluate the rotationally invariant normal-coordinate tensor.
    radius=np.linalg.norm(F[0],axis=1);ratio=hyp0f1(1.5,-K*radius**2/4)
    unit=np.divide(F[0],radius[:,None],out=np.zeros_like(F[0]),where=radius[:,None]>0)
    dF=F[1:3].transpose(1,0,2);G=(dF@dF.swapaxes(1,2))*ratio[:,None,None]**2
    dr=np.einsum('pij,pj->pi',dF,unit)
    G+=(1-ratio**2)[:,None,None]*dr[:,:,None]*dr[:,None,:]
    W=np.linalg.inv(np.linalg.cholesky(G));T=raw[1:3].transpose(1,0,2)
    defect=np.max(abs(np.linalg.eigvalsh(W@(T@T.swapaxes(1,2)-G)@W.swapaxes(1,2))))
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=np.einsum('jpd,pd->pj',raw[3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    kappa=np.linalg.eigvalsh(W@II@W.swapaxes(1,2));kg=np.max(abs(np.prod(kappa,axis=1)-K))
    if max(defect,kg)>8e-8 or np.max(abs(kappa))>model['curvature_limit']+2e-8:
        raise ArithmeticError(('true nonzero-K core',defect,kg,float(np.max(abs(kappa)))))
    return ix,z[:,ix],raw-z[:,ix],s,trans.profile(s[0])


def fit(s,bank,r,nu,times,tube):
    H=np.array(s['H']);L=s['width']*np.sqrt(np.linalg.eigvalsh(H)[-1]);kc=.95/tube
    rc=s['radius'];a=round(nu*s['angular_fraction']);j=int(avg.true_indices(r,np.array([rc]))[0])*nu+a%nu
    u=a*2*np.pi/nu
    ij=np.linalg.inv(np.array([[np.cos(u),np.sin(u)],[-rc*np.sin(u),rc*np.cos(u)]]))
    W=np.linalg.inv(plane.root(H))@ij;targets=[]
    for z in bank:
        n=np.cross(z[1,j],z[2,j]);n/=np.linalg.norm(n);b=z[3:,j]@n
        B=W@b[[0,1,1,2]].reshape(2,2)@W.T
        targets.append(np.linalg.eigh(B))
    limit=min(.65*kc*kc,.60/(L*L))
    Ks=list(limit*np.array([-.8,-.47,-.21,-.07,.07,.21,.47,.8]))
    median=float(np.clip(np.median([np.prod(v) for v,_ in targets]),-limit,limit))
    if abs(median)>1.e-3:Ks.append(median)
    result=[]
    for K in Ks:
        f,_=Cvalues(L,K);m=abs(K)/kc
        lo=max(m*m,K+f*f*(m*m-K),.05**2)
        hi=min(kc*kc,K+f*f*(kc*kc-K))
        if not hi>lo*1.000001:continue
        low,high=np.sqrt(lo),np.sqrt(hi)
        for sig in (1.,-1.):
            loss=0.;curves=[];angles=[]
            for ev,V in targets:
                opts=[]
                for v in (0,1):
                    def price(a):return (sig*a-ev[v])**2+(sig*K/a-ev[1-v])**2
                    sol=minimize_scalar(price,bounds=(low,high),method='bounded')
                    val,a=min((price(x),x) for x in (float(sol.x),low,high))
                    opts.append((val,a,float(np.arctan2(V[1,v],V[0,v]))))
                e,a,theta=min(opts);loss+=e;curves.append(a);angles.append(theta)
            result.append((loss,dict(K=float(K),normal_sign=sig,times=times.tolist(),curvature_limit=float(kc),
                         parallel_curvature_at_center=curves,angle=(np.unwrap(2*np.array(angles))/2).tolist(),
                         coordinate_radius=float(L),parallel_window=[float(low),float(high)])))
    if not result:raise ArithmeticError('empty common nonzero-curvature candidate family')
    return min(result,key=lambda x:x[0])[1]


def untouched_exterior(Y,ref,r,nu,cart,disks,t,tube):
    p=cart[0];mask=np.ones(len(p),dtype=bool)
    for d in disks:mask&=(np.sum((p-d['center'])**2,axis=1)>(d['width']+2.e-8)**2)
    ii=np.flatnonzero(mask);g,f=plane.metrics(Y[:,ii],ref[:,ii],tube)
    j=int(ii[np.argmax(g)]);T=Y[1:3,j];A=ref[1:3,j]
    W=np.linalg.inv(np.linalg.cholesky(A@A.T));lam,V=np.linalg.eigh(W@(T@T.T)@W.T)
    v=W.T@V[:,np.argmax(abs(lam-1))];v=np.rint(1e6*v/np.max(abs(v))).astype(int)
    delta=Fr(1,10**10)*sum(abs(int(q)) for q in v)
    def forms(T):
        x=[sum(int(q)*Fr(float(y)) for q,y in zip(v,col)) for col in T.T]
        return sum(max(0,abs(q)-delta)**2 for q in x),sum((abs(q)+delta)**2 for q in x)
    gl,gh=forms(T);rl,rh=forms(A)
    lower=max(Fr(0),gl/rh-1,1-gh/rl) if rl>0 else max(Fr(0),gl/rh-1)
    peak=int(ii[np.argmax(f)])
    def material(j):return [float(r[j//nu]),float((j%nu)/nu)]
    return dict(t=float(t),sites=len(ii),gram_material=material(j),focal_material=material(peak),
                gram=float(np.max(g)),focal=float(np.max(f)),initial_tangents=A.tolist(),real_tangents=T.tolist(),
                integer_direction=v.tolist(),input_radius=1.e-10,rational_finite_lower=str(lower),
                focal_neighbor_materials=[material(int(ii[k])) for k in np.argsort(-f)[:8]])

def run(c,parent,make,geom,saved):
    actual,orbit,disks,old=restore(c,parent,make);steps=3*abs(orbit[0]);tube=c['tube']
    hot=[max(old['sections'],key=lambda x:x[k])['t'] for k in ('gram','focal','ordinary','rim','opposite')]
    def radii(n):
        q=np.unique(np.r_[saved,reg.rad,np.linspace(.002,1.059,n),np.asarray(c['Plate'].SPANS).ravel(),[s['radius'] for s in disks]])
        return q[(q>.001)&(q<1.05995)]
    times=np.unique(np.rint((steps/3)*np.r_[hot,np.linspace(0.,1.,7)]).astype(int))/(steps/3)
    r=radii(61);nu=64;cart=avg.repair.cartesian(r,nu)
    bank=[actual(r,nu,113,float(t)) for t in times];models=[];gains=[[],[],[],[]];diag=[]
    for s in disks:
        model=fit(s,bank,r,nu,times,tube);models.append(model)
        vals=[field(z,r,nu,cart,s,model,t) for z,t in zip(bank,times)]
        orig,choices=trans.select(vals,0.,tube)
        for k,q in enumerate([orig,*choices]):gains[k].append(q.tolist())
        diag.append([trans.price(vals,q,tube,True) for q in [orig,*choices]])
    del bank
    outfile=c['out']/'complete-nonzero-K-hu-cores-with-actual-moving-principal-axes-and-shared-metric.json'
    obj=dict(actual_transition_parent=old['controls'],models=models,diagnostic=diag,untouched_exterior=[],
             independent=[dict(controls=g,sections=[]) for g in gains])
    reg.save(outfile,obj)
    print('SIGNED MATERIAL GAUSS CURVATURES OF THE ACTUAL HU DISKS',[round(s['K'],7) for s in models],flush=True)
    r=radii(119);nu=192;cart=avg.repair.cartesian(r,nu)
    def sections(t):
        z=actual(r,nu,177,float(t));ys=[z.copy() for _ in gains]
        for j,(s,m) in enumerate(zip(disks,models)):
            ix,Z,D,S,phi=field(z,r,nu,cart,s,m,t)
            for k,g in enumerate(gains):ys[k][:,ix]=trans.change(Z,D,S,*(phi@np.array(g[j])))
        return ys
    refs=sections(0.)
    for t in np.unique(np.rint(steps*np.r_[times,hot,np.linspace(0,1,17)]).astype(int))/steps:
        Ys=sections(t)
        obj['untouched_exterior'].append(untouched_exterior(Ys[0],refs[0],r,nu,cart,disks,t,tube))
        for k,Y in enumerate(Ys):
            row=plane.parent_law.ang.aligned.inspect(Y,refs[k],r,nu,c['flag'],tube,t==1.)
            row['t']=float(t);row['chord_debts']=plane.pair.edge_data(refs[k],Y,r,nu,tube,avg.shared)[0]
            if t==0.:row['initial_change']=float(plane.metrics(Y,refs[0],tube)[0].max())
            obj['independent'][k]['sections'].append(row)
        reg.save(outfile,obj)
    worst=max(obj['untouched_exterior'],key=lambda x:Fr(x['rational_finite_lower']))
    print('UNTOUCHED MATERIAL EXTERIOR OF EVERY HU DISK',worst,flush=True)
    for q in obj['independent']:
        print('BOTH REAL HU CAPS AFTER INSERTING NONZERO COMMON GAUSS CURVATURE DISKS',q['sections'][0]['initial_change'],plane.parent_law.peaks(q['sections']),q['sections'][-1]['signed'],flush=True)


if __name__=='__main__':
    folder=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return plane.parent_law.ang.aligned.disks.actual.run(c,folder,continuation=run)
    plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
