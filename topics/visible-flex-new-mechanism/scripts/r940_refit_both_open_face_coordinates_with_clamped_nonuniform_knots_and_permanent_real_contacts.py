"""Fit only the open material faces of the saved clamped-band mirror clocks."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r940_extend_the_clamped_high_frequency_mirror_clocks_only_over_the_distance_of_each_band as bands
from r940_rebuild_the_entire_mirror_graph_clock_and_adjust_only_the_open_faces_of_the_calibrated_spheres import clock,state,peaks,HALF


def knots(ordinary,near):
    extra=np.array(near)
    return np.unique(np.r_[np.linspace(0.,1.,ordinary+1),extra,1-extra])


def positive_basis(s, breaks):
    t=np.r_[np.repeat(breaks[0],3),breaks,np.repeat(breaks[-1],3)]
    # The retained boundary-most cubic is nonzero arbitrarily near the edge and has a cubic zero on it.
    n=len(t)-4
    spline=BSpline(t,np.eye(n),3)
    return [sparse.csr_matrix(spline(s,d)[:,3:-3]) for d in (0,1)]


def stencil(q,vr,va):
    R=positive_basis(q[:,0],vr);A=positive_basis(q[:,1],va)
    value,radial,angular=[clock.point_rows(R[i],A[j]) for i,j in ((0,0),(1,0),(0,1))]
    cutoff=sparse.diags(1-q[:,0])
    return [(cutoff@value).tocsr(),(cutoff@radial-value).tocsr(),(cutoff@angular).tocsr()]


def check_sites(size,phase,angles):
    a=np.unique(np.r_[0.,(np.arange(size[0])+phase)/size[0],.99,.994,.9994,.99986])
    b=np.unique(np.r_[0.,(np.arange(size[1])+phase)*HALF/size[1],HALF])
    arr=np.stack(np.meshgrid(a,b,indexing='ij'),axis=-1).reshape(-1,2)
    return np.vstack((arr,np.asarray(angles,dtype=float)))


def prices(surface,knots,c,group):
    q,m,j,B,g=group
    return state(surface,knots,q,m,j,B,c,g)


def rows_at(V,ginfo,ids):
    B=V[3];E,vec,dg,g,J=ginfo
    ix,k,sgn=ids.T
    x=vec[ix,:,k];w=(J[ix]@x[:,:,None])[:,:,0];gw=(g[ix]@w[:,:,None])[:,:,0]
    pieces=[]
    for j in range(2):
        delta=np.einsum('ni,nij,nj->n',w,dg[ix,j],w)
        M=sparse.diags(sgn*delta)@B[0][ix]
        for a in range(2):
            M+=sparse.diags(2*sgn*gw[:,j]*x[:,a])@B[1+a][ix]
        pieces.append(M)
    return sparse.hstack(pieces,format='csr'),sgn*E[ix,k],k


def solve(surface,knots,groups,cfg):
    train,guard,blind=groups
    n=2*train[3][0].shape[1];c=np.zeros(n)
    bank=[[set(),set()] for _ in range(2)]
    old=[peaks(prices(surface,knots,c,group)[0]) for group in groups]
    steps=[]
    for iteration in range(cfg['steps']):
        two=[prices(surface,knots,c,group) for group in (train,guard)]
        rate=np.max([peaks(x[0]) for x in two],axis=0);mat=[];res=[];scale=[]
        for l,(ginfo,group) in enumerate(zip(two,(train,guard))):
            keep=[]
            for k,sgn in enumerate((-1,1)):
                size=cfg['contacts'][l];arr=sgn*ginfo[0][:,k]
                bank[l][k].update(map(int,np.argpartition(-arr,size)[:size]))
                keep.extend((i,k,sgn) for i in sorted(bank[l][k]))
            M,y,k=rows_at(group,ginfo,np.asarray(keep))
            mat.append(sparse.diags(1/rate[k])@M);res.extend(-y/rate[k])
        A=sparse.vstack(mat,format='csr');N=A.shape[0]
        # Penalize the absolute coefficient motion. Irrelevant controls then stay at their current values.
        A=sparse.hstack((A,-A,-np.ones((N,1))),format='csr')
        cap=cfg['coefficient_limit'];trust=cfg['trust']
        upper=np.r_[np.minimum(trust,cap-c),np.minimum(trust,cap+c)]
        result=linprog(np.r_[np.full(2*n,cfg['l1_weight']),1.],
             A_ub=A,b_ub=np.array(res),bounds=[(0,max(0,z)) for z in upper]+[(0,None)],method='highs',
             options={'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8})
        if not result.success:break
        change=result.x[:n]-result.x[n:2*n]
        if not np.any(change):break
        accepted=False
        for fac in (1.,.5,.25,.125,.0625,.03125,.015625):
            z=c+fac*change
            now=[peaks(prices(surface,knots,z,g)[0]) for g in (train,guard)]
            if max(np.max(np.max(now,axis=0)/rate),0)<.99995:
                c=z;steps.append(dict(factor=fac,train=now[0].tolist(),guard=now[1].tolist(),active=len(res),
                                      maximum_coefficient=float(np.max(abs(c)))));accepted=True;break
        if not accepted:break
    new=[peaks(prices(surface,knots,c,g)[0]) for g in groups]
    return c,steps,[x.tolist() for x in old],[x.tolist() for x in new]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=Path(sys.argv[2]),Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    model=clock.near.coefficients(root,json.loads((root/'actual-fixed-nine-ppm-input.json').read_text()))
    center,k=clock.near.tabulate(model,2,cfg['physical_panels'])
    saved=json.loads((root/'face-band'/cfg['selector']/'material-face-results-by-clamped-angular-band.json').read_text())
    vr=knots(cfg['nonuniform_counts'][0],cfg['focused_knots'])
    va=HALF*knots(cfg['nonuniform_counts'][1],cfg['focused_knots'])
    profiles=[]
    for index,scales in enumerate(cfg['active_scales']):
        surface,other=clock.near.tabulate(model,index,cfg['physical_panels'])
        if not np.array_equal(k,other):raise ValueError('different physical knot sets')
        surface*=np.exp(scales)[None,None,None,:,None]
        source=root/'mirror-clocks'/cfg['selector']/f'actual-material-graph-and-interior-pose-{index}.npz'
        D=bands.decomposition(source,cfg['band_spans'])
        prev=saved[index]['chosen_on_working_grid'];w=prev['widths']
        hard=[p for row in saved[index]['all_fields'] for key in ('worst','independent_worst') for p in row.get(key,[])]
        q=[check_sites(sz,shift,hard) for sz,shift in zip(cfg['refit_grids'],(.373,.719,.857))]
        groups=[]
        for sites in q:
            m,J=bands.compose(bands.spherical_terms(sites,D,cfg['band_spans']),*w)
            B=stencil(sites,vr,va);groups.append((sites,m,J,B,clock.freeze(center,k,sites)))
        c,hist,old,new=solve(surface,k,groups,cfg)
        quant=dict(pose=(0,9)[index],family=cfg['selector'],widths=w,old=old,new=new,steps=hist,
                   max_coefficient=float(np.max(abs(c))),prior_log_lipschitz=prev['spherical_log_lipschitz'])
        m=quant['max_coefficient'];dv=float(np.min(np.diff(vr)));da=float(np.min(np.diff(va)))
        distortion=1e-6*np.sqrt(2)*HALF*np.hypot((m+6*m/dv)/HALF,6*m/da)
        if distortion>=.1 or prev['spherical_log_lipschitz']>=.03:raise ValueError('actual material extension needs another global positivity test')
        quant['spherical_added_derivative_bound']=float(distortion)
        print('SAME MIRROR CLOCKS WITH NONUNIFORM FULL FACE CONTACTS',json.dumps(quant),flush=True)
        profiles.append(quant);np.savez_compressed(out/f'clamped-contact-pose-{index}.npz',radial=vr,angular=va,
                                                   coeff=c,widths=w,steps=json.dumps(hist))
        (out/'complete-clamped-face-registration-after-contact-exchange.json').write_text(json.dumps(profiles,indent=2)+'\n')
if __name__=='__main__':main()
