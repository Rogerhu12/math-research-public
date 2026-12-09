"""Eliminate all physical similarities and the common constant tensor scale.
Use raw world coordinates throughout. Record independent geometric samples
separately from the continuous scalar feasibility theorem."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from registered_world_density_fit import Base,physical
from registered_period_return import chart,mix,lift_inverse
from moving_quadratic_world_recovery import frame
from physical_ridge_work import signed
from period_focal_repair import CAP,RAD
from canonical_joint_normal import material,report


def raw(w,t,x):
    return physical(w.f,t,x,mix(t,w.shape['times'],w.shape['control']))


class Reader:
    def __init__(self,w,shape,shift,extra):
        self.w=w;self.x=np.vstack((material(shape,shift),np.unique(np.round(extra%1,12),axis=0)))
        self.scale_time=[];self.ends={}
    def sample(self,t):
        w=self.w;B=mix(t,w.f.tp,w.f.R);b=mix(t,w.f.tp,w.f.offset)
        mark=lift_inverse(w.f.codes+b,B)[0] if t in (0.,1.) else np.empty((0,2))
        x=np.vstack((self.x,mark));W=raw(w,t,x);X=W[:,0];N,rho,G,k,U=frame(W)
        v,J=chart(x,B);ell=w.scalar((v-b)%1)[0]
        H=(J.transpose(0,2,1)@w.B@J)*np.exp(ell)[:,None,None];Q=np.linalg.inv(np.linalg.cholesky(H))
        spec=np.linalg.eigvalsh(Q@G@Q.transpose(0,2,1))
        focal=RAD*abs(k);ij=np.unravel_index(np.argmax(focal),focal.shape)
        high=np.max(focal);geom_ids=[*x[ij[0]]];ball=-1;pair=[0,0]
        kd=cKDTree(X)
        for sign in (-1,1):
            for f in (.968,1.,1.035):
                _,js=kd.query(X+sign*(f*RAD)*N,k=14);d=X[js]-X[:,None]
                d2=np.einsum('nki,nki->nk',d,d);score=sign*2*RAD*np.einsum('ni,nki->nk',N,d)/np.maximum(1e-22,d2)
                score[d2<1e-11]=-np.inf;i,j=np.unravel_index(np.argmax(score),score.shape)
                if score[i,j]>ball:ball=score[i,j];pair=[i,js[i,j]]
        if t in (0.,1.):self.ends[t]=X[-len(mark):].copy()
        if t==1.:
            a=0;b=0
            for _ in range(6):a,b=b,np.argmax(np.sum((X-X[b])**2,axis=1))
            self.chord=np.linalg.norm(X[a]-X[b]);self.chord_raw=x[[a,b]].copy()
        return [t,spec[:,0].min(),spec[:,1].max(),high,ball,*geom_ids,*x[pair[0]],*x[pair[1]],*x[spec[:,0].argmin()],*x[spec[:,1].argmax()]]
    def prices(self,ts):return np.array([self.sample(float(t)) for t in ts])


def roots(rd):
    X,Y=rd.ends[0.],rd.ends[1.];w=rd.w;out=[]
    for rec,weights in zip(w.f.sign,w.f.weights):
        data=[]
        for A,B,v in [(X[:17],Y[:17],rec),(X,Y,dict(weights=weights.tolist(),labels=list(range(len(X))),sign=rec['sign']))]:
            ww=np.array(v['weights']);ww=ww/ww.sum();i=np.array(v['labels'])
            u=A[i]-ww@A[i];v0=B[i]-ww@B[i];a=(ww*np.sum(u*u,axis=1)).sum();b=(ww*np.sum(v0*v0,axis=1)).sum()
            # The support coefficient follows by evaluating the existing signed
            # orthogonal Procrustes minimum on these same registered labels.
            c=(a+b-signed(A,B,v)[0]**2)/2
            disc=c*c-b*(a-(.30045*CAP)**2)
            data.append((c+np.sqrt(disc))/b if disc>=0 else 0.)
        out.append(min(data))
    return out,max(*out,(CAP+.11)/rd.chord)


def fit(d,end):
    ts=np.unique(d[:,0]);rows=[]
    for t in ts:
        a=d[d[:,0]==t]
        rows.append([t,a[:,1].min(),a[:,2].max(),a[:,3:].max(axis=0)[:2].max()])
    R=np.array(rows);t,l,u,z=R.T
    # Add a small measured geometric reserve away from the exactly fixed initial time.
    margin=np.minimum(1,60*t)*.0014;g=z+margin;g[-1]=max(g[-1],end+.00012)
    if g[0]>1:return None,dict(infeasible_initial_measured_ratio=g[0])
    B=max(u[0],np.max(u*g*g));alpha=(B+l[0])/2
    lower=max(np.max((u-l)/(u+l)),(B-l[0])/(B+l[0]))
    eps=lower+.00012;lo=np.maximum(g,np.sqrt(alpha*(1-eps)/l));hi=np.sqrt(alpha*(1+eps)/u)
    if np.any(lo>hi+1e-10):raise ArithmeticError('empty measured similarity interval')
    # Start from the least-changing scale among the admissible values, then
    # smooth at the irregular time stations while staying inside each interval.
    s=np.clip(np.ones_like(t),lo,hi);s[0]=1.
    for it in range(80):
        a=(s[:-2]*(t[2:]-t[1:-1])+s[2:]*(t[1:-1]-t[:-2]))/(t[2:]-t[:-2])
        s[1:-1]=np.clip(a,lo[1:-1],hi[1:-1])
    s=np.rint(s*2**40)/2**40;s[0]=1.
    return (t,s,alpha),dict(measured_optimum=lower,scale_for_end=end,chosen_constant=alpha,maximum_reach_scale_term=np.max(u*g*g),
        worst_relative_width=np.max((u-l)/(u+l)),range=[s.min(),s.max()],measurement_reserve=.0014)
def inspect(d,sol):
    t,s,a=sol;ss=np.array([mix(v,t,s) for v in d[:,0]])
    lo=d[:,1]*ss**2/a;hi=d[:,2]*ss**2/a;f=d[:,3]/ss;b=d[:,4]/ss
    return np.array([lo.min(),hi.max(),f.max(),b.max()]),np.c_[d[:,0],ss,lo,hi,f,b]
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);w=Base(p);z=w.shape
    ft=z['independent_feet'];raw0=z['independent'];extra=np.vstack((ft[:,1:3],ft[:,3:5],ft[:,5:7]))
    a=Reader(w,(47,53),.37,extra);bt=np.unique(np.r_[raw0[:,0],np.linspace(0,1,21)])
    d=a.prices(bt);rr,end=roots(a)
    # Keep the raw curvature/contact values from the actual saved prior meshes;
    # their area quadrature scales cancel exactly on returning to raw units.
    saved=d.copy();saved=saved[np.searchsorted(d[:,0],raw0[:,0])]
    saved[:,3:5]=raw0[:,3:5]*raw0[:,1,None]
    total=np.vstack((d,saved));first,m0=fit(total,end)
    if first is None:
        np.savez_compressed(o/'initial_contact_obstruction_on_the_full_raw_similarity_bank.npz',working=d,retained=saved)
        report(o,'first-raw-initial-contact-obstruction.json',m0);print('fixed initial measured obstruction',m0,flush=True);return
    e=Reader(w,(61,71),.772,np.vstack((extra,d[:,5:7],d[:,7:9],d[:,9:11],d[:,11:13],d[:,13:15])))
    tc=np.unique(np.r_[0,1,(bt[:-1]+bt[1:])/2,(np.arange(27)+.535)/27]);v=e.prices(tc);r2,e2=roots(e)
    re=Reader(w,(81,91),.194,np.vstack((extra,v[:,5:7],v[:,7:9],v[:,9:11],v[:,11:13],v[:,13:15])))
    tf=np.unique(np.r_[0,1,(np.arange(67)+.316)/67]);final=re.prices(tf);r3,e3=roots(re)
    second,m1=fit(np.vstack((total,v)),max(end,e2));last,m2=fit(np.vstack((total,v,final)),max(end,e2,e3))
    if second is None or last is None:
        np.savez_compressed(o/'independent_initial_contact_obstruction_on_the_raw_similarity_bank.npz',working=d,first_exchange=v,independent=final)
        rec=dict(first=m0,exchange=m1,last=m2);report(o,'independent-raw-initial-contact-obstruction.json',rec)
        print('independent fixed initial measured obstruction',rec,flush=True);return
    compare_1st,table1=inspect(v,first);compare_2nd,table2=inspect(final,second)
    fits,table=inspect(np.vstack((total,v,final)),last)
    t,s,alpha=last;d0=CAP
    dsign=w.f.signed([re.ends[0.],s[-1]*re.ends[1.]])
    image=(s[-1]*re.chord-CAP)/2
    info=dict(start_first=m0,exchange=m1,joined=m2,first_independent=compare_1st.tolist(),second_independent=compare_2nd.tolist(),
        table_after_exchange=fits.tolist(),terminal_scale=s[-1],terminal_scale_requirements=[rr,r2,r3],
        terminal_both_material=dsign.tolist(),unmarked_chord_lower=image,
        independent_before_exchange=True,joined_knots=len(t),raw_fields_measured=[len(d),len(v),len(final)],initial_diameter_upper=CAP)
    np.savez_compressed(o/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz',
        time=t,scale=s,common_scale=alpha,terminal_raw_chord_pair=re.chord_raw,working=d,first_exchange=v,independent=final,independent_before_repair=table2,final_join=table)
    report(o,'common-scale-and-true-world-gauge-comparison-with-all-recovered-shape-and-contact-constraints.json',info)
    print('joint raw scale, registered spectrum and real contact',info,flush=True)
if __name__=='__main__':main()
