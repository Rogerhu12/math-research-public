"""Use the saved physical world once to price two independently compensated material clocks."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
from r940_price_all_material_marks_of_the_first_finite_high_excess_annulus import exchange,compensated_rotation
from r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter import World


def hull(X):
    return X[ConvexHull(X).vertices]


def span(P,Q):
    return max(np.max(cdist(P[i:i+300],Q)) for i in range(0,len(P),300))


def shifted(P,M,k):
    return np.roll(P.reshape(-1,M,3),-k,axis=1).reshape(-1,3)@compensated_rotation(2*np.pi*k/M)


def main():
    cfgp,refp,worldp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(worldp.read_bytes()).hexdigest()!=cfg['world_sha']:
        raise ValueError('the completed world does not match the selected parent')
    old=np.load(worldp);ref=core.FrozenProfile(refp,cfg['reference_parameters'])
    pose=old['pose'];co=old['coefficients'];M=cfg['angles']
    r,t=ref.bank(cfg['radial'],M,.31);model=World(ref,r,t,cfg)
    j=model.evaluate(pose,co);P=j[:,0]
    met=core.evaluate(j,r,ref.dh(r));k=float(abs(met['curv']).max())
    shell,nn,_,_=core.shell(M)
    # A rigid disk of radius .02 completes each new moving lid. For Hausdorff
    # and diameter estimates its convex hull is already represented by the rim.
    con=hull(P);single=span(con,con)
    phase=[i*M//12 for i in [0,3,4,5,6,8,9]]
    move={i:shifted(P,M,i) for i in phase}
    ss=np.hypot(shell[:,0],shell[:,2])
    moments=[]
    for segments,angles in [(60,48),(120,96)]:
        # Divide independently in radius; each radial section is integrated using true position derivatives.
        q,wt=np.polynomial.legendre.leggauss(6);q=(q+1)/2;wt=wt/2
        borders=np.unique(np.r_[np.linspace(.02,1,segments+1),.022,.026,.418,.4356,.47549,.51,.54694,.58242,.994,.996,.998])
        rr=(borders[:-1,None]+np.diff(borders)[:,None]*q).ravel()
        wr=(np.diff(borders)[:,None]*wt).ravel()
        R=np.repeat(rr,angles);T=np.tile(np.arange(angles)*2*np.pi/angles,len(rr))
        mesh=World(ref,R,T,cfg);jets=mesh.evaluate(pose,co)
        normal=-np.cross(jets[:,1],jets[:,2]);P0=jets[:,0]
        weight=np.repeat(wr,angles)*(2*np.pi/angles)
        b=(weight[:,None]*(P0[:,[0,2]]**2)*normal[:,[0,2]]/2).sum(axis=0)
        vol=weight@(P0[:,1]*normal[:,1])
        c=P[np.isclose(r,.02,rtol=1.e-13,atol=0)].mean(axis=0)
        ang=pose[0]*pose[1]*float(ref.h(.02));area=np.pi*.02**2
        b[0]+=.5*area*np.sin(ang)*(c[0]**2+(.02*np.cos(ang))**2/4)
        vol+=area*c[1]*np.cos(ang)
        moments.append((b,vol))
        print('TRUE_CAP_ORIENTED_VOLUME_AND_HORIZONTAL_FIRST_MOMENT',segments,angles,vol,b.tolist(),flush=True)
    results=[];details=[]
    for s in cfg['scales']:
        fixed=shell[(shell[:,1]>-.809999999)|(ss>=s-1.e-9)]
        normal=nn[(shell[:,1]>-.809999999)|(ss>=s-1.e-9)]
        L=(s*P)*np.array([1.,-1.,1.])
        L[:,1]-=.81
        lowh=hull(L);fh=hull(fixed)
        Di=max(single,span(con,fh),span(fh,fh),span(lowh,fh))
        for heading in cfg['headings']:
            Q=compensated_rotation(heading*np.pi/180)
            low=L@Q
            D=max(Di,span(con,lowh@Q))
            X=np.vstack((P,low,fixed))
            for hi,lo in cfg['twelfths']:
                h=hi*M//12;l=lo*M//12
                up=move[h]
                low_end=s*move[l]@np.diag([1.,-1.,1.])@Q
                low_end[:,1]-=.81
                Y=np.vstack((up,low_end,fixed))
                lb,ub,ids,w=exchange(X,Y)
                item=dict(scale=s,heading=heading,top_twelfths=hi,lower_twelfths=lo,
                          diameter=float(D),lower=lb,finite_upper=ub,ratio=lb/D,
                          focal_required=.1*D*max(k,k/s,2.5))
                results.append(item);details.append((ids,w))
        top=max((x for x in results if x['scale']==s),key=lambda x:x['ratio'])
        print('BEST_AT_SCALE',json.dumps(top),flush=True)
    same=[v for v in results if v['scale']==1. and v['heading']==0 and v['top_twelfths']==6 and v['lower_twelfths']==6]
    center=P[np.isclose(r,.02,atol=0,rtol=2.e-14)].mean(axis=0)
    offset=float(np.hypot(center[0],center[2]))
    if same:print('TRUE_SYMMETRIC_FOUR_MARK_RMS',offset,'height',float(center[1]),'diam',same[0]['diameter'],'ratio',offset/same[0]['diameter'],flush=True)
    rank=np.argsort([a['ratio'] for a in results])[::-1]
    for i in rank[:5]:print('TWO_CLOCKS',json.dumps(results[i]),flush=True)
    i=rank[0];b=results[i];ids,w=details[i];s=b['scale']
    fixed=shell[(shell[:,1]>-.809999999)|(ss>=s-1.e-9)]
    origin=np.where(ids<len(P),0,np.where(ids<2*len(P),1,2))
    fixedids=ids[origin==2]-2*len(P)
    pi=ids[origin<2]%len(P)
    np.savez_compressed(out/'winning-two-clock-material-witness-on-the-returned-world.npz',
                        setup=json.dumps(b),origin=origin,weights=w,r=r[pi],t=t[pi],
                        fixed=fixed[fixedids],parent_sha=cfg['world_sha'])
    hphi=b['top_twelfths']*np.pi/6;lphi=b['lower_twelfths']*np.pi/6
    Q=compensated_rotation(b['heading']*np.pi/180);flip=np.diag([1.,-1.,1.])
    fixednorm=nn[(shell[:,1]>-.809999999)|(ss>=s-1.e-9)]
    continuous_debt=[]
    for time in np.linspace(0,1,17):
        Q1=compensated_rotation(time*hphi);Q2=compensated_rotation(time*lphi)@Q
        hi=P@Q1;lo=s*P@flip@Q2;lo[:,1]-=.81
        full=np.vstack((hi,lo));norm=np.vstack((met['N']@Q1,met['N']@flip@Q2))
        continuous_debt.append(core.ball_defect(full,norm,fixed,fixednorm,.1*b['diameter']))
    print('SEVENTEEN_PHASE_SAMPLED_BALL_DEBT',max(continuous_debt),continuous_debt,flush=True)
    print('ALL_ASSEMBLIES',len(results),'top_vertical_range',float(P[:,1].min()),float(P[:,1].max()),flush=True)


if __name__=='__main__':
    main()
