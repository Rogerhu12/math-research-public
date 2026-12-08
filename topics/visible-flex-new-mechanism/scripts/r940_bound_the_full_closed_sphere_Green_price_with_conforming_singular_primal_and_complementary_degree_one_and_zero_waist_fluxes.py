"""Compare a saved singular Green trial with a global degree-one angular flux and a zero-waist stream."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

from all_soft_release import C, H
from joined_material import member
from whole_round_green import TraceField, stable_sech


def rotate(x):
    return np.column_stack((-x[:, 1], x[:, 0]))


def wrapped(delta):
    return np.arctan2(np.sin(delta), np.cos(delta))


def orientation_at_cut(faces, start, size, factor):
    signs = np.zeros(size, dtype=int)
    for k in range(3):
        i, j = faces[:, k]-start, faces[:, (k+1)%3]-start
        on = (i >= 0) & (j >= 0) & (i < size) & (j < size)
        i, j = i[on], j[on]
        up, down = (j-i)%size == 1, (i-j)%size == 1
        np.add.at(signs, i[up], 1)
        np.add.at(signs, j[down], -1)
    if abs(signs[0]) != 1 or np.any(signs != signs[0]):
        raise ArithmeticError(('inconsistent cut orientation', start))
    return int(factor*signs[0])


def make_cell_block(faces, basis, area, Vvalues, angle, b0, b1, sign):
    # The angular lifts are local; their differences agree on a shared edge.
    val = Vvalues[faces]
    q = angle[faces]
    dq = wrapped(q - q[:, :1])
    if np.max(abs(wrapped(q[:,2]-q[:,1]) - (dq[:,2]-dq[:,1]))) > 2e-8:
        raise ArithmeticError('the polar angular seed meets a physical triangle')
    gu = np.einsum('nki,nk->ni', basis, val-val[:, :1])
    gt = np.einsum('nki,nk->ni', basis, dq)
    speed = np.linalg.norm(gu, axis=1)
    unit = gu / np.maximum(speed[:, None], 1e-300)
    nearzero = np.minimum(abs(np.min(val,axis=1)),abs(np.max(val,axis=1)))
    nearzero = np.where((np.min(val,axis=1)<=0)&(np.max(val,axis=1)>=0),0.,nearzero)
    blo = b0*stable_sech(np.max(abs(val),axis=1))
    bhi = b1*stable_sech(nearzero)
    return dict(F=faces,B=basis,A=area,gu=gu,gt=gt,speed=speed,unit=unit,
                lo=blo,hi=bhi,sgn=sign)


def assemble(z, rows, extent, aliases):
    V, F, u, s = z['V'], z['F'], z['u'], z['s']
    L, n, tau = len(V), len(s), 2*np.pi
    nall = L
    angle = np.arctan2(V[:, 2], V[:, 0])
    polewind = np.sum(wrapped(np.roll(angle[-n:],-1)-angle[-n:]))/tau
    pole_sign = orientation_at_cut(F,L-n,n,-1)
    if abs(abs(polewind)-1)>1e-9:
        raise ArithmeticError(('no degree-one pole registration',polewind))
    angle *= pole_sign/round(polewind)
    X=V[F]
    a,b=X[:,1]-X[:,0],X[:,2]-X[:,0]
    l=np.linalg.norm(a,axis=1)
    height=np.linalg.norm(np.cross(a,b),axis=1)/l
    advance=np.einsum('ij,ij->i',a,b)/l
    if np.min(height)<=0 or np.min(l)<=0:
        raise ArithmeticError('degenerate free physical triangle')
    B=np.zeros((len(F),3,2))
    B[:,1,0]=1./l
    B[:,1,1]=-advance/(l*height)
    B[:,2,1]=1./height
    B[:,0]=-B[:,1]-B[:,2]
    blocks=[make_cell_block(F,B,l*height/2,u,angle,1.,1.,1)]
    allu=[u]; alla=[angle]
    hh=tau*H/(n*(s[1]-s[0]))
    metadata={}
    def allocate(nids):
        nonlocal nall
        ids=np.arange(nall,nall+nids)
        nall+=nids
        return ids
    for name,start,count in (('waist',0,rows),('pole',L-n,2*rows)):
        height=hh if name=='waist' else extent
        heights=height*((1.-np.linspace(1.,0.,count+1)**1.45) if name=='waist'
                        else np.linspace(0.,1.,count+1)**1.6)
        seal_i=count if name=='waist' else 0
        cut=u[start:start+n]; acut=angle[start:start+n]
        wind=np.sum(wrapped(np.roll(acut,-1)-acut))/tau
        if abs(abs(wind)-1)>1e-9:
            raise ArithmeticError(('bad angular winding at cut',name,wind))
        th=round(wind)*tau*np.arange(n)/n
        periodic=np.unwrap(acut-th)
        if np.max(abs(np.roll(periodic,-1)-periodic))>=np.pi:
            raise ArithmeticError('seed angular trace discontinuity')
        tailmean=float(np.mean(cut))
        series=TraceField(cut,name,hh,aliases)
        ids=[]; values=[];angles=[]
        for i,t in enumerate(heights):
            if i==seal_i:
                ids.append(np.arange(start,start+n));values.append(cut);angles.append(acut)
                continue
            v=series.evaluate(t,0)[1][0]
            if i==0 and name=='waist':
                v=np.zeros(n)
            if i==count and name=='pole':
                v=np.full(n,t+tailmean)
            h=t/hh if name=='waist' else (1-t/extent)
            ang=th+h*periodic
            ids.append(allocate(n));values.append(v);angles.append(ang)
            allu.append(v);alla.append(ang)
        sign=orientation_at_cut(F,start,n,1 if name=='waist' else -1)
        loc=np.arange(n)
        for i,(t,t2) in enumerate(zip(heights,heights[1:])):
            dh=t2-t;ws=tau/n
            bvals=(H/hh,H/hh) if name=='waist' else tuple(.07*np.exp(-v)*(1+3*C*.07**2*np.exp(-2*v)) for v in (t,t2))
            uv=np.r_[values[i],values[i+1]]
            av=np.r_[angles[i],angles[i+1]]
            original_ids=np.r_[ids[i],ids[i+1]]
            for f,g in ((np.stack((loc,np.roll(loc,-1),n+np.roll(loc,-1)),axis=1),
                         [[-1/ws,0],[1/ws,-1/dh],[0,1/dh]]),
                        (np.stack((loc,n+np.roll(loc,-1),n+loc),axis=1),
                         [[0,-1/dh],[1/ws,0],[-1/ws,1/dh]])):
                g=np.broadcast_to(np.asarray(g),(n,3,2)); ar=np.full(n,.5*ws*dh)
                block=make_cell_block(f,g,ar,uv,av,min(bvals),max(bvals),sign)
                block['F']=original_ids[f]
                blocks.append(block)
        metadata[name]=dict(cut_period=round(wind),orientation=sign,outer=ids[0] if name=='waist' else ids[-1])
        if name=='pole':
            if round(wind)*sign!=1:
                raise ArithmeticError('pole flux sign')
            metadata['tail_l2']=float(np.sqrt(2*np.pi)*.07*(1+3*C*.07**2)*np.exp(-tailmean-2*extent))
            metadata['tail_speed_ratio']=float(.14*(1+3*C*.07**2)*np.exp(-tailmean-2*extent))
    joined={k:np.concatenate([x[k] if k!='sgn' else np.full(len(x['F']),x[k]) for x in blocks])
            for k in blocks[0]}
    return joined,np.concatenate(allu),np.concatenate(alla),metadata


def local_work(B,F,A,field,size):
    dots=A[:,None]*np.einsum('nki,ni->nk',B,field)
    return np.bincount(F.ravel(),weights=dots.ravel(),minlength=size)


def solve(K,rhs,locked):
    keep=np.ones(len(rhs),dtype=bool);keep[locked]=False
    sol=np.zeros(len(rhs))
    lu=splu(K[keep][:,keep].tocsc())
    sol[keep]=lu.solve(rhs[keep])
    return sol,float(np.max(abs((K@sol-rhs)[keep])))


def evaluate(z,rows,extent,aliases):
    c,v,ang,m=assemble(z,rows,extent,aliases)
    B,F,A,gu,gt=(c[k] for k in ('B','F','A','gu','gt'))
    e=c['sgn'][:,None];n=len(v)
    Kblocks=(A[:,None,None]*np.einsum('nki,nji->nkj',B,B))
    K=coo_matrix((Kblocks.ravel(),(np.repeat(F,3,axis=1).ravel(),np.tile(F,(1,3)).ravel())),
                 shape=(n,n)).tocsc()
    del Kblocks
    # Angular-period/flux correction. Its outer Neumann data is free; its value
    # at the polar tail is zero, where the fixed period has exactly the log flux.
    target_t=-e*rotate(gu)-gt
    rhs=local_work(B,F,A,target_t,n)
    theta,rt=solve(K,rhs,m['pole']['outer'])
    guide=gt+np.einsum('nki,nk->ni',B,theta[F]-theta[F][:,:1])
    res=gu-e*rotate(guide)
    d2=A*np.einsum('ni,ni->n',res,res)
    delta=float(np.sqrt(d2.sum()))
    mid=.5*(c['hi']+c['lo'])
    target_c=mid[:,None]*c['unit']
    # Independent stream for the Neumann load: zero at the physical waist.
    # An exactly constant polar tail is also enforced for a simple valid extension.
    rhs=local_work(B,F,A,target_c,n)
    chi,rc=solve(K,rhs,np.r_[m['waist']['outer'],m['pole']['outer']])
    grad=np.einsum('nki,nk->ni',B,chi[F]-chi[F][:,:1])
    lo,hi=(np.sum((a[:,None]*c['unit']-grad)**2,axis=1) for a in (c['lo'],c['hi']))
    stream=float(np.sqrt(A@np.maximum(lo,hi)+m['tail_l2']**2))
    actualmid=float(np.sqrt(A@np.sum((target_c-grad)**2,axis=1)+m['tail_l2']**2))
    table=[]
    for threshold in np.geomspace(.05,50.,70):
        bad=c['hi']>threshold*c['speed']
        tail=m['tail_l2'] if m['tail_speed_ratio']>threshold else 0.
        eb=np.sqrt(float(A[bad]@(c['hi'][bad]**2))+tail*tail)
        table.append((float(threshold),int(np.sum(bad)),float(eb),float(2*threshold*delta+2*eb)))
    best=min(table,key=lambda t:t[-1])
    return dict(vertices=n,cells=len(F),angular_normal_equation_error=rt,stream_normal_equation_error=rc,
                same_model_green_gradient_error_upper=delta,
                stream_norm_endpoint_majorant=stream,stream_midpoint_observation=actualmid,
                optimal_near_critical_cut=best,all_scanned_cuts=table,
                complete_upper_sqrtJ_intercept=stream+best[-1],coefficient_of_dirichlet_Poincare_constant=delta/2,
                upper_tail_l2=m['tail_l2'],source_pole_period=m['pole']['cut_period'],
                largest_cell_flux_indicators=np.argsort(d2)[-12:][::-1].tolist(),
                largest_cell_flux_errors=np.sort(d2)[-12:][::-1].tolist()),theta,chi


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for grid in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=grid))) as data:
            z={k:data[k] for k in ('V','F','u','s')}
        report,th,chi=evaluate(z,cfg['rows'][grid],cfg['extent'],cfg['aliases'][grid])
        report['scope']='soft piecewise-Euclidean triangles plus true conformal pieces, conforming trial traces, floating summation'
        (out/f'whole-sphere-complementary-fluxes-{grid}.json').write_text(json.dumps(report,indent=2))
        np.savez_compressed(out/f'whole-sphere-degree-one-and-waist-constant-streams-{grid}.npz',
                            theta_correction=th,stream_function=chi)
        print('FULL_MODEL_FLUX_ESTIMATES',grid,json.dumps({k:v for k,v in report.items() if k!='all_scanned_cuts'}),flush=True)


if __name__=='__main__':
    main()
