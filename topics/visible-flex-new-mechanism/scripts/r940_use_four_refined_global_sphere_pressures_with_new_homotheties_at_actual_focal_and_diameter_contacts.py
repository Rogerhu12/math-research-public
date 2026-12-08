"""Use the saved tenth world and Green solution, release spatial homotheties at geometric contacts, and reprice the full sphere."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from joined_material import member
from closed_rational_ritz import Grid,CurvatureMetric,RadialPrimitive
from global_refined_green_loads import compute
from mirrored_contact_homotheties import make_sites,DilationAndHeight
from resolved_vertical_variation import Slopes
from signed_fitted_height import BLOCKS
from ray_graph_world import source_frame,spectrum
from frozen_shape_step import save_report,chunked


def load_level(cfg,root,j,coeff):
    base=root/str(cfg['ninth_world_archive'])
    curved=root/str(cfg['certified_quadrature_archive'])
    parent=root/str(cfg['parent_archive'])
    with np.load(member(base,f'closed-sphere-two-measure-Green-fields-and-current-loads-{j}.npz')) as z:
        orig={k:z[k] for k in ['X','D','A','area','angles',*BLOCKS[:8]]}
    with np.load(member(curved,f'true-missing-side-metric-{j}-split-8.npz')) as z:
        active=set(z['original_cells']);side=z['side'];allA=z['new_density'];allarea=z['new_side_area']
    with np.load(member(parent,f'eightfold-integrated-material-vertical-and-new-world-feet-{j}.npz')) as z:
        y=z['y'];dy=z['dy'];p0=z['P']
    X,N,E,_=source_frame(p0)
    segments=[];tangents=[];n0=p=0;nold=0;err=0.
    for b,row,k,x,t,w,A,ar in Grid(orig,2,3).quadrature():
        end=nold+len(x)
        if b!=2 or row not in active:
            segments.append(orig['X'][nold:end]);tangents.append(orig['D'][nold:end]);n0+=len(x)
        elif k==0:
            nn=len(x)*24;rows=slice(n0,n0+nn);ps=slice(p,p+nn);xx=X[ps];normal=N[ps]
            dvert=dy[rows];ai=allA[rows];area=allarea[rows]
            G=area[:,None,None]*np.linalg.inv(ai)
            # The material angle tangent is the first genuine chart tangent, with a positive arclength factor.
            # The vertical covector and full metric independently check both recovered vector directions.
            e=E[ps];ds=np.sqrt(G[:,0,0])[:,None]*e[:,0]
            dt=(G[:,0,1,None]*e[:,0]+area[:,None]*e[:,1])/np.sqrt(G[:,0,0])[:,None]
            D=np.stack((ds,dt),axis=1)
            bad=np.max(abs(D[:,:,1]-dvert)/(1+abs(dvert)),axis=1)>2e-8
            if np.any(bad):
                n=normal[bad];den=1-n[:,1]**2;v=np.array([0.,1.,0.])-n[:,1,None]*n
                if min(den)<1e-8:raise ArithmeticError('ill-conditioned independent material recovery')
                rot=np.cross(n,np.array([0.,1.,0.]))
                ap=(ai[bad]@dvert[bad,:,None])[:,:,0];wrot=np.column_stack((ap[:,1],-ap[:,0]))
                D[bad]=(dvert[bad,:,None]*v[:,None]+wrot[:,:,None]*rot[:,None])/den[:,None,None]
            er=max(np.max(abs(xx[:,1]-y[rows])),np.max(abs(D[:,:,1]-dvert)/(1+abs(dvert))),
                   np.max(abs(D@D.transpose(0,2,1)-G)/(1+abs(G))),
                   np.max(abs(np.cross(D[:,0],D[:,1])/area[:,None]+normal)))
            err=max(err,float(er));segments.append(xx);tangents.append(D);p+=nn;n0+=nn
        nold=end
    if max(err,abs(p-len(p0)),abs(n0-len(y)))>3e-8:raise ArithmeticError(('full physical registration',err,p,len(p0),n0,len(y)))
    X=np.vstack(segments);D=np.vstack(tangents);b,s,_=Slopes().basis(X[:,1])
    X[:,1]+=b@coeff;D[:,:,1]*=(1+s@coeff)[:,None]
    ar=np.linalg.norm(np.cross(D[:,0],D[:,1]),axis=1)
    lv={k:orig[k] for k in ['angles',*BLOCKS[:8]]}
    print('TENTH_WORLD_FROM_SAVED_ACCEPTANCE_AND_FULL_MATERIAL_FRAMES',j,len(X),err,flush=True)
    return dict(lv,X=X,D=D,side=side,area=ar,A=ar[:,None,None]*np.linalg.inv(D@D.transpose(0,2,1)))


def prices(r):
    return np.asarray([q['norms'] for q in r]).ravel()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    src=root/str(cfg['parent_archive'])
    with np.load(member(src,cfg['parent_member'])) as z:
        P,M,d,coeff,u0,oldprices,oldareas=z['P'],z['M'],float(z['d']),z['c'],z['green'],z['norms'],z['area']
    levels=[load_level(cfg,root,j,coeff) for j in range(2)]
    g=CurvatureMetric()
    with np.load(member(root/str(cfg['ninth_world_archive']),'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as z:
        if not np.array_equal(z['knots'],g.knots):raise ArithmeticError('frozen material target')
        g.coeff[:]=z['coeff']
    target=RadialPrimitive(g);target_area=2*np.pi*target.hlim
    u,rec,loads,etaerr=compute(levels,target,u0,True)
    if max(abs(prices(rec)-oldprices))>6e-8 or max(abs(oldareas-[q['physical_area'] for q in rec]))>2e-6:
        raise ArithmeticError(('accepted parent recovery',rec,oldprices))
    sites=make_sites(P,d);fun=DilationAndHeight(sites);n=fun.n
    grad=sum(fun.gradient(lv['X'],M0) for lv,M0 in zip(levels,loads))
    for j,(lv,M0) in enumerate(zip(levels,loads)):
        np.savez_compressed(out/f'complete-tenth-world-refined-Green-and-area-physical-stresses-{j}.npz',
                            X=lv['X'],D=lv['D'],angles=lv['angles'],stress=M0,**{k:lv[k] for k in BLOCKS[:8]})
    direction=np.sin(.83*np.arange(1,n+1));direction/=np.linalg.norm(direction);h=6e-7
    if n<=fun.slopes.n:raise ArithmeticError('no new physical support')
    fd=[]
    for sgn in (1,-1):
        ls=[fun.level(lv,sgn*h*direction) for lv in levels];v,t,_,_=compute(ls,target)
        areas=np.asarray([q['physical_area'] for q in t])
        fd.append(np.r_[np.log(prices(t)),np.log(target_area-areas)])
    numeric=(fd[0]-fd[1])/(2*h);analytic=grad@direction
    test=float(max(abs(numeric-analytic)/(1+abs(analytic))))
    save_report(out,'actual-contact-banks-and-universal-curved-Green-pressure-audit.json',
                dict(sites=sites,n=n,cfg=cfg['source_git_blob'],baseline=rec,adjoints=etaerr,
                     gradient=grad,fd=numeric,exact=analytic,error=test))
    print('FOUR_GLOBAL_PRESSURES_AND_TWO_PHYSICAL_AREA_LOADS',n,etaerr,test,numeric.tolist(),analytic.tolist(),flush=True)
    if test>4e-4:raise ArithmeticError('world load derivative')
    z0=spectrum(P,d);active=set()
    for level,kind in np.unique(M[:,:2],axis=0):
        ids=np.flatnonzero((M[:,0]==level)&(M[:,1]==kind))
        for k in range(6):active.update((int(i),k) for i in ids[np.argsort(z0[ids,k])[:9]])
    hist=[];saved=set()
    for bound in (.035,.012,.060,.004):
        for exchange in range(22):
            rows=np.asarray(sorted(active),int);ids=np.unique(rows[:,0]);ii=np.searchsorted(ids,rows[:,0]);j=rows[:,1]
            ds=np.empty((len(rows),n+1));unit=np.eye(n);eps=9e-7
            for k in range(n):
                a=eps*unit[k]
                ds[:,k]=(spectrum(fun.packed(P[ids],a),d)[ii,j]-spectrum(fun.packed(P[ids],-a),d)[ii,j])/(2*eps)
            ds[:,-1]=(spectrum(P[ids],d+eps)[ii,j]-spectrum(P[ids],d-eps)[ii,j])/(2*eps)
            z=z0[rows[:,0],j];required=np.maximum(2.05e-6,np.minimum(.00020,.25*z))
            # The reference remains eligible even at a nearly active focal point.
            required=np.minimum(required,z)
            cmax=np.r_[np.full(fun.slopes.n,bound),np.tile([bound,.55*bound],len(sites))]
            opt=linprog(np.r_[np.zeros(n+1),1.],A_ub=np.vstack((np.c_[-ds,np.zeros(len(rows))],
                       np.c_[grad,np.zeros(6),-np.ones(6)])),b_ub=np.r_[z-required,np.zeros(6)],
                       bounds=[(-v,v) for v in cmax]+[(max(-.12,8.8-d),min(.12,9.58-d)),(-1.,1.)],method='highs')
            if not opt.success or opt.fun>=-4e-8:
                hist.append(dict(bound=bound,exchange=exchange,status=opt.message,objective=opt.fun))
                break
            step=opt.x[:n];dd=opt.x[-2];cuts=set();best=None
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                c=alpha*step;diam=d+alpha*dd
                limit=fun.derivative_bound(c)
                if limit>=.94:
                    hist.append(dict(alpha=alpha,bound=bound,exchange=exchange,global_derivative_bound=limit));continue
                guard=chunked(P,lambda b:spectrum(fun.packed(b,c),diam),12000)
                mins=guard.min(0);feet=np.argmin(guard,axis=0)
                info=dict(alpha=alpha,bound=bound,exchange=exchange,active=len(active),d=diam,limits=mins,feet=M[feet],global_derivative_bound=limit)
                if min(mins)<2e-6:
                    for k in range(6):cuts.update((int(i),k) for i in np.argsort(guard[:,k])[:32] if guard[i,k]<3e-6)
                    hist.append(info)
                    if alpha>=.25 and len(cuts-active)>3:break
                    continue
                ls=[fun.level(lv,c) for lv in levels];v,testrec,_,_=compute(ls,target)
                vals=prices(testrec);areas=np.asarray([q['physical_area'] for q in testrec]);mass=np.asarray([q['represented_target_area'] for q in testrec])
                info.update(norms=vals,physical_area=areas,represented_target_area=mass)
                hist.append(info)
                if (np.all(vals<oldprices*(1-1e-7)) and np.all(abs(target_area-areas)<abs(target_area-oldareas)*(1-1e-7))
                    and min(mass)>107.1788843 and max(mass)<107.2475005):
                    new=chunked(P,lambda b:fun.packed(b,c),12000)
                    np.savez_compressed(out/'complete-physical-sphere-updated-with-area-and-contact-relief-and-same-fixed-target.npz',
                                        P=new,M=M,d=diam,c=c,green=v,norms=vals,areas=areas,mass=mass,limits=mins)
                    for j,lv in enumerate(ls):
                        np.savez_compressed(out/f'accepted-whole-refined-material-frame-bank-{j}.npz',
                                            X=lv['X'],D=lv['D'],area=lv['area'],A=lv['A'],angles=lv['angles'],**{k:lv[k] for k in BLOCKS[:8]})
                    save_report(out,'entire-contact-relief-world-history.json',hist)
                    print('ACCEPTED_WORLD_CONTACT_RELIEF_AND_RESOLVED_GREEN_STEP',alpha,diam,mins.tolist(),vals.tolist(),areas.tolist(),mass.tolist(),flush=True)
                    return
            save_report(out,'entire-contact-relief-world-history.json',hist)
            if not cuts-active:break
            active.update(cuts)
    print('NO_NEW_PHYSICAL_ACCEPTANCE_AT_THESE_GLOBAL_AXIAL_AND_LOCAL_HOMOTHETY_DIRECTIONS',len(hist),flush=True)

if __name__=='__main__':main()
