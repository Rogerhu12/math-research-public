"""Stable ordinary-ball prices for the returned, actually changed, last time arc."""
import json
import sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss,legvander,legint,legval
from scipy.spatial import cKDTree
from r940_repair_the_newly_measured_focal_hotspot_through_the_entire_last_interval_of_the_actual_contracted_initial_world import Tail,Window,apply_fields,report,diverse,new_neighborhood
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import raw,HALF,TAU
from r940_locate_the_actual_registered_spherical_ball_feet_and_integrate_their_second_order_normal_chord_without_position_subtraction import pointset

def dot(a,b):return np.einsum('...i,...i->...',a,b)

@lru_cache(maxsize=None)
def rule(n):
    x,w=leggauss(n);V=legvander(x,n-1)
    ci=legint(np.eye(n),axis=0);J=.5*(legval(x,ci).T-legval(-1.,ci))
    return (1+x)/2,w/2,J@np.linalg.inv(V)

class Actual:
    def __init__(self,M,c):self.M=M;self.c=c

    def jets(self,initial,t,y,u):
        M=self.M;p=M.sh.group(y,u);w=p.seg.P.Q.sites.w
        if initial:x=M.P.position(p.left,M.old[0],14)
        else:
            a,q=M.phase(t);X=M.P.position(p.field(t,a,q),M.P.time(t)@M.old,14)
            x=apply_fields(X,t,y,w,self.c,M.sh.start,M.start)
        return raw(w,x)

    def velocities(self,initial,t,l,u,dl,du):
        on=abs(l)>HALF
        X=self.jets(initial,t,np.maximum(abs(l)-HALF,0.),u%TAU)
        a=X[:,1].copy();b=X[:,2].copy();aa=X[:,3].copy();ab=X[:,4].copy();bb=X[:,5].copy()
        a[~on]=[0.,0.,1.];aa[~on]=0.;ab[~on]=0.
        # Coordinate l increases northwards across the cylinder and across both caps.
        south=l<-HALF
        a[south]*=[-1.,-1.,1.];b[south]*=[1.,1.,-1.]
        aa[south]*=[1.,1.,-1.];ab[south]*=[-1.,-1.,1.];bb[south]*=[1.,1.,-1.]
        X[south,0,2]*=-1;X[~on,0,2]=l[~on]
        N=np.cross(a,b);N/=np.linalg.norm(N,axis=1)[:,None]
        N*=np.sign(dot(N,X[:,0]))[:,None]
        T=np.stack((a,b),axis=1);K=np.stack((dl*dot(N,aa)+du*dot(N,ab),dl*dot(N,ab)+du*dot(N,bb)),axis=1)
        G=T@T.transpose(0,2,1)
        normal_rate=-np.einsum('ni,nij->nj',np.linalg.solve(G,K[:,:,None])[:,:,0],T)
        return dl[:,None]*a+du[:,None]*b,normal_rate,N

    def integrals(self,initial,t,Q,Z,sg,n):
        if not len(Q):return np.zeros(0)
        dl=Z[:,0]-Q[:,0];du=(Z[:,1]-Q[:,1])
        du=np.where(du>np.pi,du-TAU,np.where(du<-np.pi,du+TAU,du))
        cut=[np.zeros(len(Q)),np.ones(len(Q))]
        for k in (-HALF,HALF):
            cut.append(np.clip(np.divide(k-Q[:,0],dl,out=np.zeros(len(Q)),where=dl!=0),0.,1.))
        cut=np.sort(np.stack(cut,axis=1),axis=1)
        g,w,C=rule(n);d=np.zeros((len(Q),3));ni=d.copy();height=np.zeros(len(Q))
        for lo,hi in zip(cut[:,:-1].T,cut[:,1:].T):
            ids=np.flatnonzero(hi>lo)
            for block in range(0,len(ids),max(1,130//n)):
                i=ids[block:block+max(1,130//n)];width=hi[i]-lo[i];v=lo[i,None]+width[:,None]*g
                ll=Q[i,0,None]+dl[i,None]*v;uu=Q[i,1,None]+du[i,None]*v
                F,N,_=self.velocities(initial,t,ll.ravel(),uu.ravel(),np.repeat(dl[i],n),np.repeat(du[i],n))
                F=F.reshape(len(i),n,3)*width[:,None,None];N=N.reshape(len(i),n,3)*width[:,None,None]
                prior=ni[i,None,:]+np.einsum('ab,nbj->naj',C,N)
                height[i]-=np.einsum('k,nkj,nkj->n',w,prior,F)
                d[i]+=np.einsum('k,nkj->nj',w,F);ni[i]+=np.einsum('k,nkj->nj',w,N)
        den=dot(d,d)
        if np.any(den<=0):raise ArithmeticError('different material feet did not give a resolved chord')
        return 2*self.M.r*sg*height/den

def canonical_sites(q):
    # x mod 2pi is used solely to identify duplicated chart nodes. Distinct nearby coordinates are retained.
    z=q.copy();z[:,1]%=TAU
    return z

def scan(A,t,x,y,u,initial=False):
    X,N,q=pointset(x,y,u,1.);q=canonical_sites(q)
    rim=(abs(x[:,0,2]-HALF)<1e-12);extra=np.flatnonzero(rim&(y!=0))
    if len(extra):
        # The older height tolerance may classify near-waist points as cylinder samples.
        # Rebuild those cylinder feet at the true material y=0 before pricing them.
        rim_ids=np.flatnonzero(rim);ids=np.searchsorted(rim_ids,extra);step=len(rim_ids);beg=2*len(x[::4])
        J=A.jets(initial,t,np.zeros(len(extra)),u[extra])
        normal=np.cross(J[:,1],J[:,2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        normal*=np.sign(dot(normal,J[:,0]))[:,None]
        for k in range(9):
            X[beg+k*step+ids,:2]=J[:,0,:2];N[beg+k*step+ids]=normal
    if np.any(dot(X,N)<0):raise ValueError('outward signs are inconsistent on the closed star surface')
    tree=cKDTree(X);hi=0.;rawpeak=0.;farpeak=0.;changes=0.;cnt=0;ident=0;top=None;worst=None
    R=A.M.r
    for sign in (-1,1):
        _,idx=tree.query(X+sign*R*N,k=10)
        d=X[idx]-X[:,None];den=dot(d,d);before=2*R*sign*np.einsum('nki,ni->nk',d,N)/np.maximum(den,1e-24)
        far=den>(9e-5)**2
        farpeak=max(farpeak,float(np.max(before,where=far,initial=0.)))
        a,b=np.nonzero(~far);ends=idx[a,b];left=q[a];right=q[ends];pairs=np.column_stack((left,right))
        pos,ind=np.unique(pairs,axis=0,return_inverse=True);same=np.all(pos[:,:2]==pos[:,2:],axis=1);ii=np.flatnonzero(~same)
        stable=np.zeros(len(pos));ident+=int(same[ind].sum())
        if len(ii):
            v=A.integrals(initial,t,pos[ii,:2],pos[ii,2:],sign,4)
            v2=A.integrals(initial,t,pos[ii,:2],pos[ii,2:],sign,8)
            discrepancy=abs(v2-v);v3=v2.copy();ids=np.flatnonzero(discrepancy>2e-7)
            if len(ids):v3[ids]=A.integrals(initial,t,pos[ii[ids],:2],pos[ii[ids],2:],sign,16)
            changes=max(changes,float(max(abs(v3-v2))),float(max(discrepancy)))
            stable[ii]=v3;cnt+=len(ii)
        after=before.copy();after[a,b]=stable[ind]
        k,h=np.unravel_index(before.argmax(),before.shape);wb=idx[k,h]
        if before[k,h]>rawpeak:
            rawpeak=float(before[k,h]);top=[sign,q[k].tolist(),q[wb].tolist(),float(np.sqrt(den[k,h])),float(after[k,h])]
        k,h=np.unravel_index(after.argmax(),after.shape)
        if after[k,h]>hi:
            hi=float(after[k,h]);worst=[sign,q[k].tolist(),q[idx[k,h]].tolist()]
    distance,owner=cKDTree(X-R*N).query(X+R*N,k=1);ip=int(distance.argmin());op=distance[ip]/(2*R)
    return dict(time=float(t),raw=rawpeak,stable=hi,far=farpeak,opposite=float(op),exact_duplicate_rows=ident,different_near_pairs=cnt,height_tolerance_cylinder_nodes_rebuilt=len(extra),
                independent_quadrature_change=changes,raw_maximum_feet_and_corrected_value=top,worst_ordinary=worst,worst_opposite=[q[ip].tolist(),q[owner[ip]].tolist()])

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Tail(root,aux)
    src=report(aux,'last-actual-local-world-control-on-the-contracted-sphere.json')
    if abs(src['anchor']-M.sh.start)>1e-14 or abs(src['end']-M.start)>1e-14 or not src['controls']:raise ValueError('different physical repair')
    summary=report(aux,'new-initial-stationary-curvature-repair-across-the-complete-last-time-segment.json')
    S=summary['refusal'];seeds=diverse([S['hit']]+M.hits,30);y,u=S['hit'][2:]
    seeds += [[1.01,M.start,y+dy,u+du] for dy in (-.004,-.001,0.,.001,.004) for du in (-.11,-.035,0.,.035,.11)]
    # Recover the exact 29 held phases and all previous neighborhoods, including the retained last contact.
    # The accepted step followed a rejected step and its updated material grid. Preserve the original 29-phase grid
    # as well as this new alternative by loading its saved y,u for the highest sampled curvature at the previous step.
    row=next(s for s in reversed(summary['history']) if 'accepted' in s)
    additions=new_neighborhood(row['rows'])
    B=Window(M,58,89,.859,seeds+additions,np.linspace(M.sh.start,M.start,29))
    A=Actual(M,src['controls']);rows=[];file=out/'stable-ordinary-balls-on-the-repaired-contracted-initial-world.json'
    def save():
        file.write_text(json.dumps(dict(parent=src,base=base,rows=rows)))
    base=scan(A,0.,B.B.A,B.B.y,B.B.u,True);save()
    print('TRUE INITIAL ORDINARY BALL FROM NORMAL AND WORLD LINE INTEGRATION',base,flush=True)
    for t,x in zip(B.times,B.fields(src['controls'])):
        z=scan(A,t,x,B.B.y,B.B.u);rows.append(z);save()
        print('TRUE REPAIRED ARC ORDINARY BALL',z,flush=True)
    stats=summary['new_independent_all_time_rows']
    if len(stats)!=len(rows) or max(abs(z['t']-rr['time']) for z,rr in zip(stats,rows))>1e-13:raise ValueError('source phases differ')
    outp=dict(maximum_corrected_ordinary=max([base['stable']]+[x['stable'] for x in rows]),
        minimum_opposite=min([base['opposite']]+[x['opposite'] for x in rows]),
        largest_integration_change=max([base['independent_quadrature_change']]+[x['independent_quadrature_change'] for x in rows]),
        true_maximum_curvature=max([max(r['f'] for r in stats)]+[h[0] for h in summary['last_tracked_extrema']]),
        true_metric=max(r['g'] for r in stats),origin=M.sh.start,end=M.start,macro=M.sh.coord(M.start))
    outp['finite_gates']=outp['maximum_corrected_ordinary']<1.000003 and outp['minimum_opposite']>.999997 and outp['true_maximum_curvature']<1 and outp['largest_integration_change']<2e-5
    (out/'whole-last-arc-repaired-ordinary-and-physical-curvature-summary.json').write_text(json.dumps(outp))
    print('COMPLETE ACTUAL CONTRACTED LAST WINDOW, BOTH FOOT SIGNS',outp,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
