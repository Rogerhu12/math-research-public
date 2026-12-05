"""Compact, reflected scalar coordinates for C2 physical normal perturbations of the formal 552 state."""
import hashlib,json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
import clarabel
from c9e73f4a_normal_schur import Carrier,current,variation_fields,apply_q,dot,congruence
from c9e73f4a_axial_cartesian import JointFixed, BANDS_ALL, M, Frame, restored, mesh
from c9e73f4a_native_cartesian import ORDER

AXIAL='36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4'
XYZ='0280b060a24e08457ed1b9dcb129e7791fa39b459c2550345577cced77e84c0a'
PHYSICAL='cd517016b12b48997ade7f3e7f61c99afb2f023669c59b82f5ce536b509a43a3'
METRIC='58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686'
CAP='49b7f20feb2d6590a7084072ea05f770ce52e5bab3240f3195099c52e906dbb9'
def digest(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def frozen(args):
    g,ch,_=restored(args)
    cap=Path(__file__).with_name('c9e73f4a_cap_profile.json')
    expected={args.axial:AXIAL,args.xyz:XYZ,args.physical:PHYSICAL,args.frozen:METRIC,cap:CAP}
    if any(digest(p)!=v for p,v in expected.items()):raise ValueError('different fixed physical or material state')
    if json.loads(cap.read_text())['shoulder_reference_sha256']!=METRIC:raise ValueError('wrong marked cap shoulder')
    with np.load(args.axial,allow_pickle=False) as d:surface=JointFixed(g,ch,d['coordinates'],d)
    with np.load(args.xyz,allow_pickle=False) as d:
        if str(d['material_map'])!=AXIAL or str(d['metric'])!=METRIC or not np.array_equal(d['bands'],np.asarray(BANDS_ALL)) or int(d['modes'])!=M:
            raise ValueError('incorrect 552 basis')
        co=d['coefficients'].copy()
    def base(t,u):
        X,W=surface.rows(t,u)
        return Frame(t,u,X,W,BANDS_ALL,M).full(co),W
    return g,ch,base

class Scalar:
    def __init__(self,modes=17):
        # Ends are genuine zero value, first and second jets. Outer maps stay as in 0280.
        cuts=np.array([.015,.027,.042,.057,.074,.089,.104,.117,.130,.143,.156,.170,.184,
                       .198,.214,.230,.249,.269,.292,.318,.349,.382,.425,.480,.552,.631,.716,.803,.883,.954])
        knots=np.r_[np.repeat(cuts[0],3),cuts,np.repeat(cuts[-1],3)]
        self.sp=BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,axis=0,extrapolate=False)
        self.k=2*np.arange(modes)
        self.columns=self.sp.c.shape[1]*modes
    def separable(self,t,u):
        r=[]
        for j in range(3):
            z=np.zeros((len(t),self.sp.c.shape[1]))
            good=(t>=self.sp.t[3])&(t<=self.sp.t[-4])
            z[good]=self.sp(t[good],j);r.append(z)
        return r,[np.cos(u[:,None]*self.k+j*np.pi/2)*self.k**j for j in range(3)]
    def cardinal(self,t,u,indices):
        it,iu=indices;r,a=self.separable(t,u)
        return [sparse.csr_matrix((r[ds][it,:,None]*a[du][iu,None,:]).reshape(len(it),-1))
                for ds,du in ORDER]
    def fields(self,t,u,z):
        r,a=self.separable(t,u);c=z.reshape(-1,len(self.k))
        return [r[ds]@c@a[du].T for ds,du in ORDER]

def data(base,carrier,t,u):
    Xs=[];Ws=[]
    for i in range(0,len(t),4):
        X,W=base(t[i:i+4],u);Xs.append(X);Ws.append(W)
    X=np.concatenate(Xs,axis=1);W=np.concatenate(Ws)
    Y=np.stack([carrier.on_tensor_grid(t,u,*d) for d in ORDER])
    return X,W,Y

def choose(field,K,R,t,u):
    select=set()
    for v,count in ((field,130),(K,90),(R,35)):
        n=min(count,v.size)
        select.update(np.argpartition(v.ravel(),-n)[-n:].tolist())
        for aa in np.array_split(np.arange(len(t)),min(24,len(t))):
            for bb in np.array_split(np.arange(len(u)),min(8,len(u))):
                q,z=np.unravel_index(v[aa[:,None],bb].argmax(),(len(aa),len(bb)))
                select.add(int(aa[q]*len(u)+bb[z]))
    return np.unravel_index(sorted(select),field.shape)

def scalar_map(weights,bs):
    out=sparse.csr_matrix(bs[0].shape)
    for j,b in enumerate(bs):
        if np.any(weights[j]):out+=b.multiply(weights[j,:,None])
    return out.tocsr()
def psd(matrix,jac,eps=False):
    """Clarabel cone where s=b-A*x gives (trace/2,difference/2,cross)."""
    e,f,h=matrix[:,0,0],matrix[:,0,1],matrix[:,1,1]
    de,df,dh=jac
    jac=[(de+dh)*.5,(de-dh)*.5,df]
    n=len(e);out=[]
    for i,j in enumerate(jac):
        last=np.full((n,1),float(i==0 and eps))
        out.append(-sparse.hstack([j,sparse.csr_matrix(last)]))
    order=np.arange(3*n).reshape(3,n).T.ravel()
    rhs=np.column_stack(((e+h)*.5,(e-h)*.5,f)).ravel()
    return sparse.vstack(out,format='csr')[order],rhs

def direction(base,carrier,basis,t,u,trust=.00028,initial=()):
    X,W,Y=data(base,carrier,t,u)
    G=current(X,W);ev,K,R=Frame.values(X,W)
    ids=choose(G['error'],K,R,t,u)
    active=np.unique(np.r_[np.ravel_multi_index(ids,K.shape),np.asarray(initial,dtype=int)])
    # Tighten the true geometric walls independently. Full nonlinear tests still decide each step.
    kmax=3.892042;rmax=1.284622
    physical=dict(radius=float(R.max()),curvature=float(K.max()),peak=float(G['error'].max()))
    print(json.dumps(dict(stage='normal_schur_parent',metric=METRIC,cap_metric=CAP,**physical,
        peak_normal_only=float(G['remaining'].max()),maximum_point_q=float(abs(G['q']).max()),
        optimal_normal_at_peak=float(G['q'].ravel()[G['error'].argmax()]),
        remaining_at_peak=float(G['remaining'].ravel()[G['error'].argmax()]))),flush=True)
    n=basis.columns;P=sparse.diags(np.r_[np.full(n,3e-8),0.],format='csc')
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_threads=1;opts.max_iter=110
    opts.tol_feas=opts.tol_gap_abs=opts.tol_gap_rel=1e-8
    qobj=np.r_[np.zeros(n),1.]
    # At fixed g, every outer step includes the original world at coefficient zero.
    z=np.zeros(n)
    for wave in range(7):
        ids=np.unravel_index(active,K.shape);s,u1=ids;D=basis.cardinal(t,u,ids)
        Xi=X[:,s,u1];Yi=Y[:,s,u1];Wi=W[s,u1]
        dI,dB=variation_fields(Xi,Wi,Yi)
        ji=[scalar_map(dI[...,i,j],D)*trust for i,j in ((0,0),(0,1),(1,1))]
        jb=[scalar_map(dB[...,i,j],D)*trust for i,j in ((0,0),(0,1),(1,1))]
        E=G['E'][ids];B=G['II_w'][ids];I=np.eye(2)+E;nobs=len(s)
        rows=[];rhs=[];cones=[]
        for sign in (1.,-1.):
            row,r=psd(sign*E,[sign*x for x in ji],True)
            rows.append(row);rhs.append(r);cones.extend(clarabel.SecondOrderConeT(3) for _ in range(nobs))
            row,r=psd(kmax*I+sign*B,[kmax*x+sign*y for x,y in zip(ji,jb)])
            rows.append(row);rhs.append(r);cones.extend(clarabel.SecondOrderConeT(3) for _ in range(nobs))
        jr=D[0].multiply((2*dot(Xi[0],Yi[0])*trust)[:,None])
        rows.append(sparse.hstack([jr,sparse.csr_matrix((nobs,1))]));rhs.append(rmax*rmax-R[ids]**2)
        cones.append(clarabel.NonnegativeConeT(nobs))
        eye=sparse.eye(n);rows.append(sparse.hstack([sparse.vstack([eye,-eye]),sparse.csr_matrix((2*n,1))]))
        rhs.append(np.ones(2*n));cones.append(clarabel.NonnegativeConeT(2*n))
        sol=clarabel.DefaultSolver(P,qobj,sparse.vstack(rows,format='csc'),np.concatenate(rhs),cones,opts).solve()
        if str(sol.status) not in ('Solved','AlmostSolved'):raise ArithmeticError(str(sol.status))
        z=np.array(sol.x[:n])*trust
        S=basis.fields(t,u,z);trial=apply_q(X,Y,S,1.)
        ee,kk,rr=Frame.values(trial,W);measure=np.maximum(abs(ee[0]),abs(ee[1]))
        vul=np.maximum(0.,measure-sol.x[n])+np.maximum(0.,kk-kmax)+np.maximum(0.,rr-rmax)
        extra=np.setdiff1d(np.ravel_multi_index(choose(vul,kk,rr,t,u),K.shape),active)
        extra=extra[vul.ravel()[extra]>1e-7]
        print(json.dumps(dict(stage='normal_true_exchange',wave=wave,stations=nobs,columns=n,
            model=sol.x[n],realized=measure.max(),curvature=kk.max(),radius=rr.max(),new=len(extra))),flush=True)
        if not len(extra):break
        active=np.union1d(active,extra)
    return z

def finite_derivative(base,carrier,sc):
    t=np.array([.045,.089,.11464285714285716,.182957672,.25390178571428573,.61])
    u=np.array([.027,.1324,.21871847588283372,.75,1.5])
    X,W,Y=data(base,carrier,t,u)
    q=1e-4*np.cos(np.arange(sc.columns)*.12823)
    fields=sc.fields(t,u,q);di,db=variation_fields(X,W,Y)
    Jh=[np.einsum('k...ij,k...->...ij',v,np.stack(fields)) for v in (di,db)]
    h=3e-4;e=[]
    lo=current(apply_q(X,Y,fields,-h),W);hi=current(apply_q(X,Y,fields,h),W)
    for key,pred in zip(('E','II_w'),Jh):
        diff=(hi[key]-lo[key])/(2*h)
        e.append(float(np.max(abs(diff-pred)/(1+abs(pred)))))
    if not np.isfinite(e).all() or max(e)>2e-7:raise ArithmeticError(('true physical first variation',e))
    print(json.dumps(dict(stage='true_fixed_map_derivative',stations=X.shape[1]*X.shape[2],relative_scaled_error=e)),flush=True)
def baseline(f,g,physical):
    from fractions import Fraction
    t=np.array([0.,2.**-22,.0029,.031,.13,.258,.477,.709,.971,1.])
    u=np.array([0.,.089,.41,1.093,np.pi/2]);X,W=f(t,u)
    old=np.stack(g.world_jets(t,u)).transpose(0,2,3,1)
    with np.load(physical,allow_pickle=False) as d:
        c=np.array([float(Fraction(x)) for x in d['coefficients'].ravel()])*float(Fraction(d['scale'].item()))/.0015
        y=Frame(t,u,old,W,tuple(map(tuple,d['bands'])),int(d['modes'])).full(c)
    err=np.max(abs(X-y),axis=(1,2,3))
    if not np.all(np.isfinite(err)) or max(err)>4e-10:raise ArithmeticError(('same 552 embedding',err))
    print(json.dumps(dict(stage='exact_ancestor_numeric_replay',parent=XYZ,physical=PHYSICAL,material=AXIAL,metric=METRIC,cap_metric=CAP,max_six_jets=err.tolist())),flush=True)
def audit(base,carrier,basis,t,u,z,steps):
    rows=[dict(peak=-1.,curvature=-1.,radius=-1.) for _ in steps]
    for j in range(0,len(t),5):
        tt=t[j:j+5];X,W,Y=data(base,carrier,tt,u);q=basis.fields(tt,u,z)
        for a,r in zip(steps,rows):
            T=apply_q(X,Y,q,a) if a else X
            ev,cur,rad=Frame.values(T,W)
            pk=np.max(abs(ev))
            if pk>r['peak']:
                k,i,l=np.unravel_index(abs(ev).argmax(),ev.shape);r.update(peak=float(pk),station=[float(tt[i]),float(u[l])],branch=int(k))
            r['curvature']=max(r['curvature'],float(cur.max()));r['radius']=max(r['radius'],float(rad.max()))
    for a,r in zip(steps,rows):r.update(alpha=a,kD=2*r['curvature']*r['radius'])
    print(json.dumps(dict(stage='whole_mapped_world',sites=[len(t),len(u)],values=rows)),flush=True)
    return rows
def main():
    import argparse
    from c9e73f4a_native_exchange import original_grid
    p=argparse.ArgumentParser(description=__doc__)
    for name in 'source warm collar state anchor frozen guide harmonic carrier metadata axial physical xyz output'.split():p.add_argument(name,type=Path)
    p.add_argument('--modes',type=int,default=17);p.add_argument('--trust',type=float,default=.00028)
    args=p.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    g,ch,base=frozen(args);baseline(base,g,args.physical)
    carrier=Carrier.sample(base,np.linspace(0,1,81),modes=15)
    sc=Scalar(args.modes);finite_derivative(base,carrier,sc)
    t0,u0=mesh(g);te=np.unique(np.r_[np.linspace(0,1,91),g.base.ends,g.sp.t,g.conformal_breaks,
        sc.sp.t,.11464285714285716,.182957672,.182856,.1826965283320032,.2284090909090909,.25390178571428573])
    ue=np.unique(np.r_[np.linspace(0,np.pi/2,91),.027240391996316563,.1326249979803088,.1324,.21871847588283372])
    z=direction(base,carrier,sc,te,ue,args.trust)
    out=args.output/'direction.npz';np.savez_compressed(out,carrier_knots=carrier.basis.t,carrier_coefficients=carrier.basis.c,
        scalar_knots=sc.sp.t,scalar_coefficients=sc.sp.c@z.reshape(-1,len(sc.k)),
        parent=XYZ,geometry=PHYSICAL,material=AXIAL,metric=METRIC,cap_metric=CAP)
    steps=(0.,1.,.5,.25,.1,.05,.02)
    first=audit(base,carrier,sc,t0,u0,z,steps);zero=first[0]
    good=[r for r in first[1:] if r['peak']<zero['peak']-1e-8 and r['curvature']<3.89205 and r['radius']<1.284623 and r['kD']<9.99975]
    if not good:
        print(json.dumps(dict(stage='real_guard_rejected',state=digest(out))),flush=True);return
    alphas=(0.,)+tuple(r['alpha'] for r in sorted(good,key=lambda x:x['peak'])[:2])
    t,u=original_grid(g,ch);a=audit(base,carrier,sc,t,u,z,alphas)
    tt=np.unique(np.r_[t0,t0[:-1]+.213*np.diff(t0)]);uu=np.unique(np.r_[u0,u0[:-1]+.213*np.diff(u0)]);b=audit(base,carrier,sc,tt,uu,z,alphas)
    if abs(a[0]['peak']-.0038643664177828727)>2e-10 or abs(b[0]['peak']-.0038701533708342677)>2e-10:
        raise ArithmeticError(('frozen nonzero 552 source failed independent grid replay',a[0],b[0]))
    valid=[j for j in range(1,len(alphas)) if all(w[j]['peak']<w[0]['peak']-1e-8 and w[j]['curvature']<3.89205
                                                   and w[j]['radius']<1.284623 and w[j]['kD']<9.99975 for w in (a,b))]
    winner=min(valid,key=lambda j:max(a[j]['peak'],b[j]['peak'])) if valid else 0
    print(json.dumps(dict(stage='actual_frozen_normal_outcome',parent=XYZ,material=AXIAL,metric=METRIC,cap_metric=CAP,
        shape=digest(out),alpha=alphas[winner],accepted=bool(winner),target_peaks=[a[winner]['peak'],b[winner]['peak']])),flush=True)
if __name__=='__main__':main()
