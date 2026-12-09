"""Register two measured closed torus families with exact material anchors.

The shape fields come from the saved affine and spherical-support families.
The optimization uses interpolated metrics only to propose material shears.
The independent comparisons evaluate the physical tangent vectors again.
"""
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates, spline_filter
from scipy.optimize import linprog
from scipy.sparse import hstack, vstack
from geometry import Basis
from anchored_positive_physical_pairs import Anchors, SH
from released_world_and_full_metric import Base, weights, sync
from shoot_actual_periods_and_project_contact import Station
from gauss_support_on_two_period_return import Section, physical
from constant_area_parallel_repair import report
from anchor_product_target import Tensor

def points(shape,offset):
    return np.stack(np.meshgrid(*[(np.arange(i)+offset)/i for i in shape],indexing='ij'),axis=-1).reshape(-1,2)

def grams(T):
    return T@T.transpose(0,2,1)

class Movie:
    def __init__(self,base,data,raw,support,variant):
        self.base=base
        self.target=data
        self.variant=variant
        self.times=PchipInterpolator(raw['times'],raw['controls'],axis=0)
        self.support=PchipInterpolator(support['time'],support['control'],axis=0)
        self.axes=support['axes']
        self.integral=points((47,53),.397)
        self.area=np.sqrt(np.linalg.det(grams(base.fields(0.,self.integral)))).mean()
    def target_frame(self,q):
        a=self.base.fields(0.,q)
        b=self.base.fields(1.,q)
        ref=(grams(a)+1.017**2*grams(b))/2
        return Tensor(q).point(self.target['tensor'],float(self.target['common_scalar']))@np.linalg.inv(np.linalg.cholesky(ref))
    def section(self,t):
        self.t=t
        if self.variant==0:
            self.coef=np.r_[weights(t)@self.target['affine'],sync(t)[1]]
        else:
            self.coef=self.times(t)
        self.raw_control=None
        st=self.station(self.integral)
        if self.variant==1:
            sec=Section(st,self.coef,self.axes)
            self.scale=sec.s
            self.raw_control=sec.proj@self.support(t)
        else:
            self.scale=physical(st,self.coef)[-1]
    def station(self,q):
        return Station(self.base,self.t,(len(q),1),q,self.area,None)
    def tangents(self,q):
        st=self.station(q)
        _,T,n,dn,scale=physical(st,self.coef)
        T*=self.scale/scale
        if self.raw_control is None:
            return T
        a=self.axes[:,:3]
        cut=self.axes[:,3]
        k=n@a.T
        x=np.maximum(0.,(k-cut)/(1-cut))
        f=(1-cut)*x**4/8
        df=x**3/2
        dd=1.5*x*x/(1-cut)
        # C_h dn includes the derivatives of both the height and its
        # spherical gradient. dn is independent of the positive dilation.
        T+=((f-k*df)@self.raw_control)[:,None,None]*dn
        vec=a[None,:,:]-k[:,:,None]*n[:,None,:]
        return T+np.einsum('nk,nsk,nkj->nsj',dd*self.raw_control,np.einsum('nsj,kj->nsk',dn,a),vec,optimize=True)

class Lookup:
    def __init__(self,movie,sh=(61,73)):
        self.sh=np.array(sh)
        G=grams(movie.tangents(points(sh,0.))).reshape(*sh,2,2)
        self.coeff=[spline_filter(G[:,:,i,j],order=3,mode='grid-wrap') for i,j in ((0,0),(0,1),(1,1))]
    def at(self,q):
        p=(q*self.sh).T
        c=[map_coordinates(f,p,order=3,mode='grid-wrap',prefilter=False) for f in self.coeff]
        return np.stack((c[0],c[1],c[1],c[2]),axis=1).reshape(-1,2,2)

def chart(q,layers):
    y=q.copy()
    jac=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
    for axis,C in enumerate(layers):
        ax=axis%2
        B=Basis(y,*SH,1)
        h=B.jets(C)[:,:,0]
        M=np.broadcast_to(np.eye(2),jac.shape).copy()
        M[:,ax]+=h[:,1:3]
        jac=M@jac
        y[:,ax]+=h[:,0]
        y%=1.
    return y,jac

def spectrum(G,J,W):
    P=W@J.transpose(0,2,1)
    e,V=np.linalg.eigh(P@G@P.transpose(0,2,1))
    return e,P.transpose(0,2,1)@V

def peak(e):
    return max(1.-e[:,0].min(),e[:,1].max()-1.)

def step(ax,anc,q,lookup,W,layers):
    y,J=chart(q,layers)
    G=lookup.at(y)
    e,V=spectrum(G,J,W)
    old=peak(e)
    delta=np.zeros(2)
    delta[ax]=1.e-5
    dg=(lookup.at(y+delta)-lookup.at(y-delta))/(2.e-5)
    basis=Basis(y,*SH,1).b
    rows=[]
    rhs=[]
    for j,sg in ((0,-1),(1,1)):
        v=V[:,:,j]
        k=sg*(e[:,j]-1)
        # Include both signs and all active spatial regions.
        ids=np.unique(np.r_[np.argsort(-k)[:300],np.arange(0,len(q),9)])
        a=np.einsum('ni,nij,nj->n',v,dg,v)
        b=2*np.einsum('ni,ni->n',v,G[:,:,ax])
        grad=basis[0][ids].multiply(a[ids,None])
        for m in range(2):
            grad+=basis[1+m][ids].multiply((b*v[:,m])[ids,None])
        rows.append(sg*grad)
        rhs.extend(-k[ids])
    Jx=vstack(rows)
    Jx=hstack((Jx,-Jx,-np.ones((Jx.shape[0],1))),format='csr')
    n=anc.A.shape[1]
    equal=np.column_stack((anc.A,-anc.A,np.zeros(len(anc.A))))
    res=linprog(np.r_[np.full(2*n,.0009),1.],A_ub=Jx,b_ub=rhs,A_eq=equal,b_eq=np.zeros(len(equal)),
                bounds=[(0.,.009)]*(2*n)+[(0.,2.)],method='highs')
    zero=np.zeros(SH)
    if res.success:
        d=res.x[:n]-res.x[n:2*n]
        for alpha in (1.,.5,.25,.125,.0625):
            trial=anc.exact(ax,alpha*d)
            if trial is None:continue
            C,f,lo,_=trial
            p,jac=chart(q,[*layers,C])
            if peak(spectrum(lookup.at(p),jac,W)[0])<old-5.e-6:
                return C,f,lo,1
    return zero,np.zeros(len(anc.free),np.int64),1.,0

def mix(times,t,array):
    k=np.clip(np.searchsorted(times,t,'right')-1,0,len(times)-2)
    v=(t-times[k])/(times[k+1]-times[k])
    v=v*v*(3.-2.*v)
    return (1-v)*array[k]+v*array[k+1]

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    base=Base(p)
    data=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    raw=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    sup=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    anc=Anchors(p)
    extra=np.unique(sup['feet'][:,1].reshape(-1,2),axis=0)
    if len(extra)>250:extra=extra[np.linspace(0,len(extra)-1,250).astype(int)]
    q=np.vstack((points((31,37),.422),anc.m,extra))
    held=np.vstack((points((43,53),.763),anc.m,extra))
    ts=np.unique(np.r_[0.,1/32,1/16,1/16+15/16*base.f.time,np.linspace(0,1,21)])
    ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(81)+.529)/81])
    ans={};summary=[]
    for variant in (0,1):
        film=Movie(base,data,raw,sup,variant)
        W=film.target_frame(q)
        Wh=film.target_frame(held)
        cw=[];integers=[];lows=[];steps=[]
        for t in ts:
            film.section(t)
            approx=Lookup(film)
            row=[];ii=[];rr=[];count=0
            for k in range(4):
                C,f,lo,ac=step(k%2,anc,q,approx,W,row)
                row.append(C);ii.append(f);rr.append(lo);count+=ac
            cw.append(row);integers.append(ii);lows.append(rr);steps.append(count)
        cw=np.array(cw)
        measures=[];feet=[]
        for t in ht:
            film.section(t)
            layers=mix(ts,t,cw)
            y,J=chart(held,layers)
            n=len(held)
            T=film.tangents(np.vstack((held,y)))
            e0=spectrum(grams(T[:n]),np.broadcast_to(np.eye(2),J.shape),Wh)[0]
            e1=spectrum(grams(T[n:]),J,Wh)[0]
            measures.append([e0[:,0].min(),e0[:,1].max(),e1[:,0].min(),e1[:,1].max(),np.linalg.det(J).min()])
            feet.append(held[[np.argmin(e1[:,0]),np.argmax(e1[:,1])]])
        m=np.array(measures)
        h=dict(variant=variant,nodes=len(ts),held_times=len(ht),sites=len(held),
            accepted=int(np.sum(steps)),exact_single_layer_lower=float(np.min(lows)),
            exact_map_determinant_lower=float(np.prod(np.min(lows,axis=0))),
            parent=[m[:,0].min(),m[:,1].max()],registered=[m[:,2].min(),m[:,3].max()],
            sampled_det_min=m[:,4].min())
        suffix=str(variant)
        for name,val in [('control',cw),('rational_free',integers),('lower',lows),('feet',feet),('measures',m),('accepted',steps)]:
            ans[name+suffix]=np.array(val)
        summary.append(h)
        print('anchored registration completed',h,flush=True)
    np.savez_compressed(o/'four_spatially_and_temporally_global_anchored_layers_on_two_saved_physical_tori.npz',
                        times=ts,held_times=ht,pivots=anc.piv,free=anc.free,**ans)
    report(o,'ten_exact_anchors_and_full_material_shear_spectra_on_the_two_released_area_tori.json',dict(variants=summary))
if __name__=='__main__':main()
