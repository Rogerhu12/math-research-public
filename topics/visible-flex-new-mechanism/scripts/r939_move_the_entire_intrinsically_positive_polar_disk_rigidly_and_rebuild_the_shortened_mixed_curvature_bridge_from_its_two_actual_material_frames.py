"""Rebuild the mixed annulus between the live sub-ppm shoulder and a rigid copy of the entire connected positive disk. All three embedding coordinates and their actual derivatives are read on both sides."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import r939_release_the_entire_positive_curvature_disk_of_the_sealed_spindle_by_a_fixed_metric_darboux_height_and_two_affine_planar_coordinates as disk

base=disk.base;arc=disk.arc;g=disk.g;TAU=disk.TAU
MIRROR=np.array([1.,1.,-1.])
ELL=.0017
R=.29628
signs=lambda span:np.array([1.,span,1.,span*span,span,1.])[:,None,None,None]


def yaw(theta):
    a=np.cos(theta);b=np.sin(theta)
    return np.array([[a,b,0.],[-b,a,0.],[0.,0.,1.]])


def pose(W,parameters):
    Z=W@yaw(parameters[0]);Z[0]+=parameters[1:]
    return Z


class Rims:
    def __init__(self,src,hard,a,c,t,cut,parameters):
        self.src=src;self.hard=hard;self.t=t;self.lo=ELL;self.hi=cut;self.span=cut-ELL;self.par=parameters
        with np.load(a.input/'aligned_parent'/c['disk_darboux']['collars'][str(t)]) as f:
            self.grid=f['x'];self.u=f['u'];self.F=arc.spec.integ.Harmonic(self.u)
            C=f['C']
        Y=hard.get(False,t,np.array([0.]),self.u)[:,0];W=src.read([0.],self.u)[:,0]
        self.state=dict(t=t,base=Y-W,controls=C)
    def lower(self,x,u,W):
        Y=np.empty_like(W);a=x<0.
        if a.any():Y[:,a]=self.hard.get(False,self.t,x[a],u)
        if (~a).any():Y[:,~a]=base.collar.reconstruct(W[:,~a],x[~a],u,self.F,self.grid,self.state,self.hard)
        return Y
    def get(self,right,t,p,u):
        x=self.lo+self.span*p;W=self.src.read(x,u)
        if t==0.:return signs(self.span)*W
        V=pose(W,self.par) if right else self.lower(x,u,W)
        return signs(self.span)*V
    def read(self,blend,x,u,W):
        p=(x-self.lo)/self.span
        out=np.empty_like(W);low=p<=0;hi=p>=1;free=~(low|hi)
        if low.any():out[:,low]=self.lower(x[low],u,W[:,low])
        if hi.any():out[:,hi]=pose(W[:,hi],self.par)
        if free.any():out[:,free]=signs(1/self.span)*blend.eval(p[free],u,signs(self.span)*W[:,free])
        return out


def network(x,u,W,cut,skip):
    sel=np.unique(np.r_[np.arange(0,len(x),3),0,np.flatnonzero(x<=0)[-1],np.argmin(abs(x-cut)),len(x)-1]).astype(int)
    up=np.arange(0,len(u),skip);points=W[0][sel][:,up].reshape(-1,3)
    pts=np.concatenate((points,points*MIRROR));pairs=cKDTree(pts).query_pairs(.50,output_type='ndarray')
    chord=np.linalg.norm(pts[pairs[:,0]]-pts[pairs[:,1]],axis=1);r0=.2978
    G=coo_matrix((2*r0*np.arcsin(chord/(2*r0)),pairs.T),shape=(len(pts),len(pts))).tocsr();G=G+G.T
    nz=len(pts)//2
    lower=sel[x[sel]<=0];upper=sel[x[sel]>=cut]
    def ids(which):
        le=np.unique(np.linspace(0,len(which)-1,min(4,len(which))).round().astype(int))
        ip=np.searchsorted(sel,which[le])
        return (ip[:,None]*len(up)+np.arange(len(up),dtype=int)).ravel(),which[le]
    li,lo=ids(lower);hi,hu=ids(upper)
    initial_lo=points[li];hpoints=pts[np.r_[hi,hi+nz]]
    U=dijkstra(G,directed=False,indices=li)[:,np.r_[hi,hi+nz]]
    if not np.all(np.isfinite(U)):raise ArithmeticError('Unconnected initial two-rim graph')
    D=np.linalg.norm(initial_lo[:,None]-hpoints,axis=2);k=1.0000011;r=.2875
    minimum=2*r*np.sin(np.minimum(np.pi/2,D/(2*r*k)))
    normals=g.unit(np.cross(W[2][hu][:,up],W[1][hu][:,up])).reshape(-1,3)
    return U*k,minimum,lo,hu,up,hpoints[:len(hi)],normals


def margins(net,source,N,par):
    U,L,lo,hu,up,P,M=net
    Q=yaw(par[0]);p=P@Q+par[1:];m=M@Q
    p=np.concatenate((p,p*MIRROR));m=np.concatenate((m,m*MIRROR))
    d=p[None]-source[:,None];l=np.linalg.norm(d,axis=2);sq=l*l
    ns=np.einsum('ik,ijk->ij',N,d);nt=np.einsum('jk,ijk->ij',m,d)
    return [U-l,l-L,(sq-2*R*abs(ns))/(.2+2*l),(sq-2*R*abs(nt))/(.2+2*l)]


def select(net,lower):
    src=lower[0].reshape(-1,3);normal=g.unit(np.cross(lower[2],lower[1])).reshape(-1,3)
    def error(v):
        a=margins(net,src,normal,v)
        return np.r_[np.concatenate([np.minimum(0.,d-.005).ravel() for d in a]),.03*v]
    starts=[np.array([q,0.,0.,0.]) for q in (0.,-.72,.72,-1.45,1.45)]
    bounds=([-1.65,-.30,-.30,-.17],[1.65,.30,.30,.17]);out=[]
    for start in starts:
        fit=least_squares(error,start,bounds=bounds,max_nfev=28,xtol=1.e-8,ftol=1.e-8)
        v=fit.x;vals=[float(q.min()) for q in margins(net,src,normal,v)]
        out.append(dict(parameters=v.tolist(),minimums=vals,merit=max(0.,-min(vals))+.0001*np.linalg.norm(v)))
    horizontal=least_squares(lambda w:error(np.r_[w,0.]),min(out,key=lambda q:q['merit'])['parameters'][:3],bounds=(bounds[0][:3],bounds[1][:3]),max_nfev=28)
    v=np.r_[horizontal.x,0.];vals=[float(q.min()) for q in margins(net,src,normal,v)]
    out.append(dict(parameters=v.tolist(),minimums=vals,merit=max(0.,-min(vals))+.0001*np.linalg.norm(v),common_rigid_pose_of_reflected_caps=True))
    return sorted(out,key=lambda r:r['merit'])

def hull_width(rows):
    op=rows.reshape(-1,3)
    P=np.concatenate((op,op*MIRROR));rad=float(np.max(np.linalg.norm(P,axis=-1)))
    lat=np.linspace(0,np.pi/2,97);az=TAU*np.arange(224)/224
    L,A=np.meshgrid(lat,az,indexing='ij')
    rays=np.stack((np.cos(L)*np.cos(A),np.cos(L)*np.sin(A),np.sin(L)),axis=-1).reshape(-1,3)
    lo=np.inf
    for block in np.array_split(rays,96):
        p=block@P.T;lo=min(lo,float(np.min(np.ptp(p,axis=1))))
    err=2*rad*(np.pi/(4*96)+np.pi/224)
    return dict(finite_direction_minimum=lo,net_lipschitz_deduction=err,all_direction_estimate=lo-err,
                unmarked_estimate_from_initial_slab=(lo-err-2*.733036756005)/2,point_count=len(P))

def main(a,c):
    start=time.perf_counter();src=base.Cache(base.collar.Native(base.collar.original.Source(a,c)));hard=base.transport.CachedHard(a,c)
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as f:
        x,u,W=f['x'],f['u'],f['W']
    K=base.flatten(W);kk=(K['det']/np.linalg.det(K['G'])).reshape(len(x),len(u))
    passed=(kk.min(axis=1)>.20)&(x>.45);ix=np.flatnonzero(np.logical_and.accumulate(passed[::-1])[::-1])[0];cut=float(x[ix])
    if cut>=.90:raise ArithmeticError(('no sufficiently wide connected positive disk',cut))
    net=network(x,u,W,cut,4);U,L,lo,hu,up,p,nn=net
    output=dict(cut=cut,first_exact_curved_disk_metric=True,actual_reference_angular_sample=len(u),initial_intrinsic_graph_edges_bound=.5,
       terminal_path_screens_assumed_radius=.2875,whole_tube_design_radius=R,times=[])
    def save():
        output['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(output,allow_nan=False)+'\n')
    save()
    xv=np.unique(np.r_[np.linspace(ELL,cut,62),0.,ELL-.000037,ELL+.000037,cut-.000037,cut+.000037,cut+.001,1.,1.22,1.55])
    uv=TAU*(np.arange(97)+.431)/97;V=src.read(xv,uv)
    for t in (.25,.5,.75,1):
        lower=hard.get(False,t,x[lo],u)[:,:,up];pose_tests=select(net,lower)
        record=dict(t=t,screened=pose_tests,families=[]);output['times'].append(record);save();choices=[pose_tests[0]['parameters'],[0.,0.,0.,0.]]
        horizontal=next(q['parameters'] for q in pose_tests if q.get('common_rigid_pose_of_reflected_caps'))
        if np.linalg.norm(choices[0])<1.e-5:choices=choices[:1]
        if min(np.linalg.norm(np.subtract(horizontal,q)) for q in choices)>.002:choices.append(horizontal)
        for i,par in enumerate(choices):
            rims=Rims(src,hard,a,c,t,cut,np.array(par));best=None;rows=[]
            for rr,rp,ra in ((.22,.22,.22),(.12,.31,.18),(.37,.19,.31)):
                b=base.transport.World(rims,t,TAU*(np.arange(640)+.281)/640,0.,rr,rp,ra)
                Y=rims.read(b,xv,uv,V);stats=base.transport.graph.full(Y,V,xv,uv)
                merit=max(abs(np.log(stats['mu'])))+1.2*np.log1p(max(0.,R*max(abs(np.asarray(stats['principal'])))-1))+6*max(q['penetration'] for q in stats['normal_balls'])
                rows.append(dict(widths=[rr,rp,ra],diagnostics=stats,score=float(merit)))
                if best is None or merit<best[0]:best=merit,b,(rr,rp,ra),Y
            _,b,widths,Y=best;Z=rims.read(b,x,u,W)
            full=base.transport.graph.full(Z,W,x,u);full['file']=arc.spec.save_npz(a.out/f'shortened-actual-mixed-bridge-with-rigid-positive-disk-{t}-{i}.npz',x=x,u=u,W=Z)
            full['new_disk_spectrum']=g.report(np.stack((W[:,x>=cut],Z[:,x>=cut])))
            full['original_curved_collar']=g.report(np.stack((V[:,(xv>=0)&(xv<=ELL)],Y[:,(xv>=0)&(xv<=ELL)])))
            proof_set=np.concatenate((Z[0,0],Z[0,np.flatnonzero(x>=cut)[::3]].reshape(-1,3)))
            full['candidate_final_support_width']=hull_width(proof_set)
            record['families'].append(dict(poses=par,proposals=rows,chosen=widths,complete=full))
            save()
    output['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
