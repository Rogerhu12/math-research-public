"""Move the actual large Hu cores in all six rigid directions and bend the intervening annulus."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_rebuild_the_two_hu_caps_with_a_moving_rigid_core_subject_to_the_true_opposite_label_chord_and_two_signed_poses as broad
import r940_eliminate_every_free_hu_annular_vertex_by_an_equilibrated_exact_three_coordinate_chord_network as net

core,shared=broad.core,broad.shared


def apply(z,r,m,radii,p):
    W,W1,W2=[np.repeat(a,m) for a in broad.cutoff(r,*radii)]
    B=4*W*(1-W);B1=4*(1-2*W)*W1;B2=4*((1-2*W)*W2-2*W1**2)
    R=Rotation.from_rotvec(p[:3]).as_matrix()
    D=z@(R-np.eye(3)).T;D[0]+=p[3:6];v=p[6:9]
    yy=z+W[None,:,None]*D;yy[0]+=B[:,None]*v
    yy[1]+=W1[:,None]*D[0]+B1[:,None]*v
    yy[3]+=W2[:,None]*D[0]+2*W1[:,None]*D[1]+B2[:,None]*v
    yy[4]+=W1[:,None]*D[2]
    return yy


def normalize(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1.e-14)


def edges(x,xx,r):
    n=len(x);u=normalize(np.cross(xx[1],xx[2]));h=shared.marks(x,x)[0][n:-32]
    points=np.r_[x,-x,h,-h]
    tree=cKDTree(points)
    near=tree.query(x,k=11)[1][:,1:];anti=cKDTree(-x).query(x,k=6)[1]+n
    hard=cKDTree(np.r_[h,-h]).query(x,k=3)[1]+2*n
    rows=np.c_[near,anti,hard];i=np.repeat(np.arange(n),rows.shape[1]);j=rows.ravel()
    # Nearest material neighbors do not necessarily contain the first contact
    # of opposite normal balls. Include the two distinct center searches.
    for sign in (-1.,1.):
        points_outer=np.r_[x-sign*r*u,-x+sign*r*u]
        jj=cKDTree(points_outer).query(x+sign*r*u,k=6)[1]
        i=np.r_[i,np.repeat(np.arange(n),6)];j=np.r_[j,jj.ravel()]
    return np.unique(np.c_[i,j][i!=j],axis=0),h


def shapes(y,T0):
    N=normalize(np.cross(y[1],y[2]));T=y[1:3].transpose(1,0,2)
    G=T@T.swapaxes(1,2);W=T0
    metric=np.linalg.eigvalsh(W@G@W.swapaxes(1,2))
    # The direct determinant is also recorded. A tiny numerical guard is used
    # only in the construction objective; independent prices use the old kernel.
    det=np.maximum(np.linalg.det(G),1.e-20)
    II=np.einsum('ipd,pd->pi',y[3:],N)
    tr=(II[:,0]*G[:,1,1]-2*II[:,1]*G[:,0,1]+II[:,2]*G[:,0,0])/det
    prod=(II[:,0]*II[:,2]-II[:,1]**2)/det;gap=np.sqrt(np.maximum(0.,.25*tr**2-prod))
    return N,metric,np.c_[tr/2-gap,tr/2+gap]


def selected(start,ref,z,r,m,radii,tube,flag,threshold):
    y=apply(z,r,m,radii,start);x=y[0]
    T=ref[1:3].transpose(1,0,2);T0=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    NN,eg,cur=shapes(y,T0);pair,h=edges(x,y,tube);i,j=pair.T
    n=len(x);A=np.r_[ref[0],-ref[0],h,-h]
    actual0=np.linalg.norm(A[i]-A[j],axis=1);kap=np.sqrt(1.000001/.999999)
    lo=2*tube*np.sin(np.minimum(np.pi/2,actual0/(2*tube*kap)))
    upper=actual0<2*tube
    hi=np.full(len(pair),np.inf);hi[upper]=2*tube*kap*np.arcsin(actual0[upper]/(2*tube))
    def lens(X,N):
        B=np.r_[X,-X,h,-h];d=B[j]-B[i];ds=np.linalg.norm(d,axis=1);dot=np.einsum('pj,pj->p',d,N[i])
        chord=(2*tube*abs(dot)-ds**2)/np.maximum(ds**2,.045**2)
        signed=[]
        masks=j<2*n
        for sg in (1.,-1.):
            N2=np.r_[N,-N];jj=j[masks]
            gap=np.linalg.norm(d[masks]-sg*tube*(N2[jj]+N[i[masks]]),axis=1)
            value=np.full(len(pair),-2.);value[masks]=1-gap/(2*tube);signed.append(value)
        return np.stack([(lo-ds)/tube,(ds-hi)/tube,chord,*signed])
    def top(v,num):
        num=min(len(v),num);return np.argpartition(v,len(v)-num)[-num:]
    loads=lens(x,NN);ix=np.unique(np.concatenate([top(row,62) for row in loads]))
    ig=top(np.max(abs(eg-1),axis=1),44);ik=top(np.max(abs(cur),axis=1),64)
    feat=np.unique(np.r_[i[ix],j[ix][j[ix]<n],ig,ik,np.arange(0,n,max(1,n//125))])
    ax,ay=shared.marks(ref[0,feat],x[feat])
    weights=[shared.make_weights(ax,ay,sign,25) for sign in (1,-1)]
    i,j,lo,hi=i[ix],j[ix],lo[ix],hi[ix];pair=pair[ix]
    def residual(param):
        yy=apply(z,r,m,radii,param);u,ev,cv=shapes(yy,T0);l=lens(yy[0],u)
        pos=np.maximum(l,0.);mag=np.maximum(np.abs(ev[ig]-1)-.27,0.)
        f=np.maximum(tube*np.abs(cv[ik])-.95,0.)
        dx,dy=shared.marks(ref[0,feat],yy[0,feat])
        mass=np.array([shared.signed_rms(dx,dy,sign,w) for sign,w in zip((1,-1),weights)])
        # Distinct penalties on the actual two-sided rolling balls, chord layers
        # and complete Gram. No arbitrary scale or separate per-foot pose.
        return np.r_[.39*mag.ravel(),.73*f.ravel(),2.3*pos[:2].ravel(),
                     .74*pos[2].ravel(),1.35*pos[3:].ravel(),
                     18*np.maximum(0.,threshold-mass),.045*param[:6],.15*param[6:]]
    return residual


def run(c,parent,make,geometry,saved):
    actual,orb,disks,_=core.restore(c,parent,make)
    raw=json.loads(next(parent.rglob('changed-hu-caps-from-the-opposite-label-chord-and-moving-entire-core.json')).read_text())
    prev={v['choice']:v['sections'] for v in raw['independent'] if v['sections'] and v['sections'][-1]['t']==1}
    if prev[3][-1]['true_opposite_chord']<.55 or max(s['opposite'] for s in prev[1])<5:
        raise ArithmeticError('the actual repaired chord and the large-colliding rigid core are both required')
    path=c['out']/'full-rigid-hu-core-and-independent-annular-displacement-after-the-two-real-opposite-feet.json'
    tube=c['tube'];flag=c['flag'];S=int(abs(orb[0]))
    witness=raw['witness'];branches=(3,1)
    knots=np.unique(np.rint(S*np.linspace(0,1,5)).astype(int))/S;result=dict(parent_choices=list(branches),knots=knots.tolist(),fits=[],independent=[])
    def radius_grid(k):
        joins=np.asarray([raw['choices'][j]['radii'] for j in branches]).ravel()
        # Every restored ancestor reads some of its true stored radii directly.
        # Keep its exact material center rows on construction and audit grids.
        r=np.unique(np.r_[np.linspace(.012,1.056,k),witness['radii'],joins,saved,core.reg.rad,
                          [site['radius'] for site in disks],np.asarray(c['Plate'].SPANS).ravel()])
        return r[(r>.001)&(r<1.0599)]
    def frame(data,choice,r,m,t):
        z,ref=data;return broad.transport(z,ref,r,m,t,choice)
    angular=192
    master=np.unique(np.concatenate([radius_grid(k) for k in (18,26,33,81)]));master_ref=actual(master,angular,179,0.)
    master_cache={0.:master_ref}
    def real(t):
        tt=float(t)
        if tt not in master_cache:master_cache[tt]=actual(master,angular,179,tt)
        return master_cache[tt]
    graph_bank={};soft_network=[]
    hard=shared.marks(master_ref[0,:1],master_ref[0,:1])[0][1:-32]
    for j in branches:
        choice=raw['choices'][j];rad=choice['radii'];p=np.zeros((len(knots),9));report=[]
        graph_bank[j]=net.network(master_ref,master,angular,rad[0],hard);graph=graph_bank[j]
        for k in range(len(knots)-1,0,-1):
            t=knots[k]
            if k+1<len(knots):p[k]=t/knots[k+1]*p[k+1]
            first=p[k].copy()
            # Evaluate all ancestor frames on the same fixed 192-angle lattice.
            # Subsample only after the full inherited physical jets are built.
            original=frame((real(t),master_ref),choice,master,angular,t)
            start_shape=apply(original,master,angular,rad,p[k]);stress=net.solve(graph,start_shape,24);cert=stress['certificate']
            ncore=len(graph['ids']);anchors=graph['anchor'];soft=anchors<2*ncore;ai=anchors[soft]%ncore
            opposite=np.where(anchors[soft]<ncore,1.,-1.)
            B=original[0,graph['ids'][ai]];loads=cert['boundary_load'][soft]*opposite[:,None]
            anchor0=B@Rotation.from_rotvec(p[k,:3]).as_matrix().T+p[k,3:6]
            scale=2*net.P/float(cert['upper'])
            def stress_excess(u):
                moved=B@Rotation.from_rotvec(u[:3]).as_matrix().T+u[3:6]
                return float(cert['ratio']-1+scale*np.sum(loads*(moved-anchor0)))
            soft_network.append(dict(choice=j,t=float(t),phase='before_fit',numerator=cert['lower'],denominator=cert['upper'],
                     free=stress['all_soft_count'],edges=stress['edge_count'],upper_trial=stress['heuristic_upper']))
            for rcount,m,phase in ((18,24,0),(26,32,1),(33,48,2)):
                r=np.unique(np.r_[np.linspace(.012,1.056,rcount),witness['radii'],rad])
                ri=np.searchsorted(master,r);ai=(phase+np.arange(m)*(angular//m))%angular
                ids=(ri[:,None]*angular+ai[None,:]).ravel()
                if np.max(abs(master[ri]-r))>1.e-12:raise ArithmeticError('a retained material radius was lost')
                ref=master_ref[:,ids];z=original[:,ids]
                threshold=.817*t*t*(3-2*t)
                lo=np.r_[[-1.05]*3,[-.90]*3,[-.22]*3];hi=-lo
                if choice['fraction']==1. and rcount==18:
                    # With this translation both antipodal cores undergo the
                    # same origin-centered rotation. Every mutual chord and
                    # both of its signed normal tests then equal the initial values.
                    d=t*t*(3-2*t)*(np.array(choice['fit_shift'])+choice['gain']*np.array(choice['direction']))
                    available=[p[k].copy()]
                    for axis in np.eye(3):
                        for angle in (-.72,-.32,0.,.32,.72):
                            rot=angle*axis;shift=-Rotation.from_rotvec(rot).as_matrix()@d
                            trial=np.r_[rot,shift,np.zeros(3)]
                            if np.all(trial>=lo) and np.all(trial<=hi):available.append(trial)
                    def total(trial):
                        residual=selected(trial,ref,z,r,m,rad,tube,flag,threshold)(trial)
                        return float(residual@residual)
                    p[k]=min(available,key=total)
                unlocked=selected(p[k],ref,z,r,m,rad,tube,flag,threshold)
                def f(u):return np.r_[unlocked(u),9*max(0.,stress_excess(u))]
                sol=least_squares(f,p[k],bounds=(lo,hi),max_nfev=14,x_scale=np.r_[[.43]*3,[.21]*3,[.085]*3],ftol=2.e-6,xtol=2.e-6)
                report.append(dict(t=float(t),samples=[len(r),m],old=float(f(p[k])@f(p[k])),new=float(sol.fun@sol.fun)))
                p[k]=sol.x
            print('TRUE SIX-PARAMETER CORE AND THE THREE ANNULUS VARIABLES',j,t,first.tolist(),p[k].tolist(),flush=True)
        result['free_network']=soft_network
        result['fits'].append(dict(choice=j,coefficients=p.tolist(),steps=report));core.reg.save(path,result)
    def clock(t,values):
        k=np.clip(np.searchsorted(knots,t)-1,0,len(knots)-2);u=(t-knots[k])/(knots[k+1]-knots[k])
        return (1-u)*values[k]+u*values[k+1]
    for j in branches:
        for gain in (0.,.35,.70,1.):
            result['independent'].append(dict(choice=j,gain=gain,sections=[]))
    m=angular;r=master;ref=master_ref
    for t in np.unique(np.rint(3*S*np.r_[np.linspace(0,1,17),knots]).astype(int))/(3*S):
        z=real(t)
        for out in result['independent']:
            j=out['choice'];choice=raw['choices'][j];p=np.array(result['fits'][branches.index(j)]['coefficients'])
            base=frame((z,ref),choice,r,m,t);y=apply(base,r,m,choice['radii'],out['gain']*clock(t,p))
            row=core.plane.parent_law.ang.aligned.inspect(y,ref,r,m,flag,tube,t==1)
            row['t']=float(t);idx=[int(core.avg.true_indices(r,np.array([v]))[0])*m+int(round(f*m))%m for v,f in zip(witness['radii'],witness['fractions'])]
            row['original_forced_opposite_chord']=float(np.linalg.norm(y[0,idx].sum(axis=0)))
            pick=np.arange(0,len(y[0]),max(1,len(y[0])//1200));ax,ay=shared.marks(ref[0,pick],y[0,pick])
            row['signed_lower']=[shared.signed_rms(ax,ay,sg,shared.make_weights(ax,ay,sg,30)) for sg in (1,-1)]
            if t==1.:
                g=graph_bank[j];stats=net.solve(g,y,50);cert=stats['certificate']
                row['freely_placed_entire_annulus']=dict(numerator=cert['lower'],denominator=cert['upper'],
                      true_lower_ratio=cert['ratio'],placement_upper=stats['heuristic_upper'],free_vertices=stats['all_soft_count'],edges=stats['edge_count'])
                np.savez_compressed(c['out']/('free-annulus-choice-%d-gain-%03d.npz'%(j,round(100*out['gain']))),
                      initial=g['init'],edges=g['edges'],upper=g['cap'],anchor=g['anchor'],coordinates=cert['anchors'],
                      flow=cert['flows'],conductance=cert['conductance'],anchor_load=cert['boundary_load'],
                      placement=stats['placed'],P=net.P,J=net.J,L=net.L)
                print('EXACT EQUILIBRATED LOWER AND CONSTRUCTIVE UPPER AFTER ELIMINATING ALL ANNULAR VERTICES',
                      j,out['gain'],row['freely_placed_entire_annulus'],flush=True)
            out['sections'].append(row)
        core.reg.save(path,result)
    for out in result['independent']:
        a=out['sections'];print('INDEPENDENT WHOLE HU FULL RIGID CORE AND ANNULUS',out['choice'],out['gain'],
              core.plane.parent_law.peaks(a),a[-1]['original_forced_opposite_chord'],
              max(min(v['signed_lower']) for v in a),'INITIAL',core.plane.parent_law.peaks(a[:1]),flush=True)


if __name__=='__main__':
    folder=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return core.plane.parent_law.ang.aligned.disks.actual.run(c,folder,continuation=run)
    core.plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
