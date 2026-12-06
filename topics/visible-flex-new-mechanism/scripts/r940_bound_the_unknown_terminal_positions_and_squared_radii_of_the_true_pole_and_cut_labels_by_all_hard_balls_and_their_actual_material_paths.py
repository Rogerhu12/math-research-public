"""Jointly bound an unknown terminal material position and its squared radius.

The hard frame is the real eta-shifted terminal negative belt. The free
positions are not taken from any preceding scalar fit or polyhedral cap.
"""
from pathlib import Path
import json
import numpy as np
import cvxpy as cp
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from scipy.integrate import cumulative_trapezoid
import regional
from nested import surf,h,dot
R=.94634
EPS=1.e-6
SCALE=np.sqrt((1+EPS)/(1-EPS))

def initial_graph(ref,stride):
    n=len(ref.s);cols=np.arange(0,n,2*stride)
    iy=np.arange(0,len(ref.y),stride);ia=np.arange(0,len(ref.alpha),stride)
    nr=len(iy);ns=len(cols)
    speed=lambda J,k:np.linalg.norm(J[...,k,:],axis=-1)
    sy=speed(ref.raw,1)[np.ix_(iy,cols)]
    vr=.5*(sy[1:]+sy[:-1])*np.diff(ref.y[iy])[:,None]
    tr=np.load('cap/cut-cap-0-actual-transitions.npz')
    jt=tr['jets'];jt_s=np.rint(tr['s']*n/surf.cap.PERIOD).astype(int)%n
    vcap=np.empty((len(ia)-1,ns))
    ac=ref.alpha[ia]
    for j,k in enumerate(cols):
        used=jt_s==k;aa=np.r_[ac,tr['alpha'][used]]
        sp=np.r_[speed(ref.capjet[ia,k],1),speed(jt[used],1)]
        ix=aa.argsort();acc=cumulative_trapezoid(sp[ix],aa[ix],initial=0)
        vcap[:,j]=np.diff(np.interp(ac,aa[ix],acc))
    vert=np.vstack((vr,vcap))
    speed_s=np.vstack((speed(ref.raw,2)[np.ix_(iy,cols)],speed(ref.capjet,2)[np.ix_(ia[1:],cols)]))
    horiz=(speed_s+np.roll(speed_s,-1,axis=1))*surf.cap.PERIOD/(2*ns)
    nodes=np.arange(horiz.size).reshape(horiz.shape)
    src=np.r_[nodes.ravel(),nodes[:-1].ravel()]
    dst=np.r_[np.roll(nodes,-1,axis=1).ravel(),nodes[1:].ravel()]
    weights=np.r_[horiz.ravel(),vert.ravel()]
    # Near-pole chart is y=sqrt((B+R)^2-x^2) on the whole indicated square.
    # The arc upper bound follows by integration along a straight x,z segment.
    X=ref.capjet[-1,cols,0];b=surf.cap.B+surf.cap.R
    if max(abs(X[:,[0,2]]).ravel())>.025:raise ValueError('pole point outside regular chart')
    if max(abs(X[:,1]-np.sqrt(b*b-X[:,0]**2)))>1e-9:raise ValueError('unexpected polar profile')
    pole=np.hypot(X[:,2],X[:,0]*b/np.sqrt(b*b-X[:,0]**2))
    src=np.r_[src,nodes[-1]];dst=np.r_[dst,np.full(ns,nodes.size)];weights=np.r_[weights,pole]
    nc=nodes.size+1
    G=sparse.csr_matrix((np.r_[weights,weights],(np.r_[src,dst],np.r_[dst,src])),shape=(nc,nc))
    marks=int(np.gcd(ns,len(ref.hard.j)));stations=np.arange(marks)*ns//marks
    d,p=dijkstra(G,directed=False,indices=stations,return_predecessors=True)
    points=np.vstack((ref.raw[iy][:,cols,0].reshape(-1,3),
        ref.capjet[ia[1:]][:,cols,0].reshape(-1,3),[[0.,b,0.]]))
    return nodes,iy,ia,cols,stations,d,p,points

def solve(ref,geo,all_fields,out,stride):
    nodes,iy,ia,cols,stations,L,pre,X0=geo
    n=len(ref.s);m=len(stations)
    # Use every fixed upper edge mark in this chart, and every corresponding
    # real opposite lower hard mark for the rolling restrictions.
    hard_ids=stations*len(ref.hard.j)//nodes.shape[1]
    if np.any(hard_ids*nodes.shape[1]!=stations*len(ref.hard.j)):raise ValueError('disjoint original hard material grids')
    j=ref.hard.j[hard_ids]
    H=j[:,0];N=surf.unpack(j)
    initial=ref.raw[0,cols[stations],0]
    bot=-H;nbot=-N
    owners=np.r_[H,bot];normal=np.r_[N,nbot]
    centers=np.vstack((owners+R*normal,owners-R*normal))
    q=cp.Variable(3);f=cp.Variable();cap=cp.Parameter(m)
    ell=cp.Parameter(m);csq=np.sum(centers**2,axis=1);hsq=np.sum(H*H,axis=1)
    cons=[cp.sum_squares(q)<=2*f,
        f+(hsq-cap)/2<=H@q,
        H@q<=f+(hsq-ell)/2,
        centers@q<=f+(csq-R**2)/2]
    upper=cp.Problem(cp.Maximize(f),cons);lower=cp.Problem(cp.Minimize(f),cons)
    targets=[('exact-polar-material-point',nodes.size)]
    # Four distinguished cap stages and two interior return stations.
    for y in (.54,.96,1.34):
        i=int(np.argmin(abs(ref.y[iy]-y)))
        for k in range(0,16):
            targets.append(('return-'+str(float(ref.y[iy[i]]))+'-'+str(k),int(nodes[i,k*nodes.shape[1]//16])))
    old=np.load('cap/cut-cap-0-rectangular.npz')
    for alpha in (.64,.90,1.16,1.42):
        i=int(np.argmin(abs(ref.alpha[ia]-alpha)))
        for k in range(0,16):
            targets.append(('cap-'+str(float(ref.alpha[ia[i]]))+'-'+str(k),
                int(nodes[len(iy)-1+i,k*nodes.shape[1]//16])))
    # Add the first actual transition at three true cap bearings.
    for k in (0,1,2,4,6,8,10,12,14):
        c=k*nodes.shape[1]//16
        mix=old['mix'][ia,cols[c]]
        i=int(np.argmax(np.linalg.norm(np.diff(mix,axis=0),axis=1)))
        targets.append(('cut-transition-'+str(k),int(nodes[len(iy)-1+i,c])))
    label_ids=np.flatnonzero(ref.labels==1);pole_ids=np.flatnonzero(ref.labels==3)
    center=pole_ids[np.argmin(np.linalg.norm(ref.table[pole_ids][:,[0,2]],axis=1))]
    records=[];cert={}
    for k,(name,i) in enumerate(targets):
        if i==nodes.size:mat=center
        else:
            row,col=np.unravel_index(i,nodes.shape)
            mat=(iy[row]*n+cols[col]) if row<len(iy) else label_ids[ia[row-len(iy)+1]*n+cols[col]]
        lengths=L[:,i]*SCALE
        initial_chord=np.linalg.norm(initial-X0[i],axis=1)
        rad_low=2*R*np.sin(np.minimum(np.pi/2,initial_chord/(2*R*SCALE)))
        cap.value=lengths**2;ell.value=rad_low**2
        entry=dict(name=name,material=int(mat),xyz0=X0[i].tolist(),
            original_scalar_radius=float(np.linalg.norm(X0[i])),
            candidate_radii={s:float(a[mat,0]) for s,a in all_fields.items()})
        for tag,problem in (('lower',lower),('upper',upper)):
            try:problem.solve(solver='CLARABEL',max_iter=140,tol_feas=3.e-10,tol_gap_abs=3.e-9)
            except cp.error.SolverError:problem.solve(solver='SCS',eps=1.e-7,max_iters=20000)
            entry[tag+'_status']=problem.status
            if f.value is None:continue
            fd=float(f.value);Y=np.array(q.value);mult=[np.asarray(c.dual_value).ravel() for c in cons]
            entry[tag]=float(np.sqrt(max(0,2*fd)))
            entry[tag+'_lift_slack']=float(2*fd-Y@Y)
            entry[tag+'_Y']=Y.tolist()
            # Keep every dual coefficient and every original path contributing
            # to the upper bound. Paths are recoverable from the full graph.
            for j0,a in enumerate(mult):cert[f'{k}-{tag}-dual-{j0}']=a
            if tag=='upper':
                a=mult[1];entry['active_true_paths']=np.flatnonzero(a>1.e-6).tolist()
                entry['active_hard_balls']=np.flatnonzero(mult[3]>1.e-6).tolist()
        records.append(entry)
        if k==0 or name.startswith('cut-transition-0'):
            print('UNKNOWN_LIFT_ANCHOR',stride,json.dumps(entry),flush=True)
    np.savez_compressed(out/f'initial-material-paths-and-free-polar-duals-{stride}.npz',
        initial_path_lengths=L,predecessors=pre,return_rows=iy,cap_rows=ia,s_columns=cols,
        graph_shape=nodes.shape,hard_stations=stations,hard_edge=H,hard_normal=N,ball_centers=centers,
        targets=[v for _,v in targets],**cert)
    valid=[r for r in records if 'upper' in r]
    summary=dict(stride=stride,pairs=len(targets),solved=len(valid),hard=m,
        isempty=[r['name'] for r in records if 'upper' not in r],min_upper=min((r['upper'] for r in valid),default=None))
    for s in all_fields:
        margins=[r['candidate_radii'][s]-r['upper'] for r in valid]
        if margins:
            i=int(np.argmax(margins));summary[s]=dict(above=int(sum(x>0 for x in margins)),
                maximum_excess=margins[i],label=valid[i]['name'])
    return records,summary

def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(.95);fields={}
    for p in Path('scalars').glob('*.npz'):
        a=np.load(p);fields[p.stem]=a['radial_two_jet'] if 'radial_two_jet' in a else a['r']
    results={}
    for stride in (2,1):
        full,summary=solve(ref,initial_graph(ref,stride),fields,out,stride)
        results[str(stride)]=dict(sites=full,summary=summary)
        print('UNKNOWN_POLAR_AND_CUT_LIFT',json.dumps(summary),flush=True)
        (out/'all-free-spatial-radius-windows.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
