"""Fit quadratic and positive convex ridge potentials to the same sampled inner parallel surface."""
import json,time,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r939_move_true_spindle_sections_and_the_entire_upper_disk_with_spatial_fields_selected_from_the_unmarked_closed_spectral_loads import switch


def ridges(spec):
    rows=[]
    for elev in spec['elevations']:
        for theta in np.arange(spec['azimuths'])*2*np.pi/spec['azimuths']:
            v=np.array([np.cos(theta)*np.cos(elev),np.sin(theta)*np.cos(elev),np.sin(elev)])
            for c in spec['thresholds']:rows.append((v,c))
    return rows

def design(X,N,r,ridges,width):
    Y=X-r*N;x,y,z=Y.T;a,b,c=N.T
    cols=[a*x,a*y+b*x,b*y,c*z,-a,-b];scale=np.array([1.,1.,-1.])
    for v,u in ridges:
        q=v*scale
        cols.append(.5*((N@v)*switch((Y@v-u)/width)[0]+(N@q)*switch((Y@q-u)/width)[0]))
    return np.column_stack(cols)

def full(X,N,r,theta,ridges,width):
    a,c,b,z,h,k=theta[:6];A=np.array([[a,c,0],[c,b,0],[0,0,z]])
    Y=X-r*N
    grad=Y@A-np.array([h,k,0]);HN=N@A
    for w,(v,t) in zip(theta[6:],ridges):
        if w<=0:continue
        for direction in (v,v*np.array([1.,1.,-1.])):
            s,d,_=switch((Y@direction-t)/width)
            grad+=(.5*w*s)[:,None]*direction
            HN+=(.5*w*d*(N@direction)/width)[:,None]*direction
    return np.einsum('ni,ni->n',grad,N),HN,grad-r*HN,np.linalg.eigvalsh(A)

def fit(D,ridges,op):
    n=len(D);m=D.shape[1];values=np.r_[np.zeros(m),-1.];delta=op['positive_floor']
    init=np.ones(m+1)*0;init[0]=init[2]=init[3]=1.
    rows=np.unique(np.r_[np.arange(0,n,max(1,n//900)),np.argsort(D@init[:-1])[:220]])
    dirs=list(np.arange(12)*np.pi/12);history=[]
    for sweep in range(35):
        A=[np.column_stack((-D[rows],np.ones(len(rows))))];B=[np.zeros(len(rows))]
        for ang in dirs:
            x=np.cos(ang);y=np.sin(ang);h=np.zeros(m+1);h[:3]=[-x*x,-2*x*y,-y*y];A.append(h[None]);B.append([-delta])
        if ridges:
            norm=np.zeros(m+1);norm[6:m]=1
            A.append(norm[None]);B.append([op['total_ridge']])
        trace=np.zeros(m+1);trace[[0,2,3]]=1
        sol=linprog(values,A_ub=np.vstack(A),b_ub=np.concatenate(B),A_eq=trace[None,:],b_eq=[3.],
              bounds=[(delta,3.),(-1.5,1.5),(delta,3.),(delta,3.),(-3.,3.),(-3.,3.)]+[(0.,op['total_ridge'])]*len(ridges)+[(None,None)],method='highs-ds',
              options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        if not sol.success:raise ArithmeticError(("Convex potential exchange",sol.message))
        t=sol.x[:-1];vals=D@t;ev,V=np.linalg.eigh([[t[0],t[1]],[t[1],t[2]]])
        bad=np.flatnonzero(vals<sol.x[-1]-1e-7);new=bad[np.argsort(vals[bad])[:180]]
        history.append([int(len(rows)),float(sol.x[-1]),float(vals.min()),float(ev[0])])
        ok=True
        if len(bad):rows=np.union1d(rows,new);ok=False
        if ev[0]<delta-1e-8:dirs.append(np.arctan2(V[1,0],V[0,0]));ok=False
        if ok:return t,float(vals.min()),history
    # A lower support bound only uses this actual positive definite A and nonnegative weights.
    if ev[0]<delta-1e-8:raise ArithmeticError('Complete 2 by 2 positive matrix guard failed')
    return t,float(vals.min()),history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);op=cfg['convex_flow'];start=time.perf_counter();records=[]
    def emit(kind,**extra):
        a=dict(kind=kind,seconds=time.perf_counter()-start,**extra);records.append(a);(out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_CONVEX_FLOW',kind,json.dumps(a,allow_nan=False),flush=True)
    for row in op['sources']:
        j=row['frame'];X=[];N=[];sizes=[];K=[]
        for name in row['worlds']:
            with np.load(src/name) as f:
                X.append(f['W'][0]);N.append(f['N']);K.append(float(abs(f['K']).max()));sizes.append(len(f['N']))
        with np.load(src/row['hard']) as f:X.append(f['X']);N.append(f['N']);sizes.append(len(f['N']))
        X=np.vstack(X);N=np.vstack(N)
        if abs(np.linalg.norm(N,axis=1)-1).max()>2e-8:raise ValueError('Physical normals must have unit norm')
        for group,RG in (('quadratic',[]),('convex_ridge',ridges(op))):
            if group=='convex_ridge' and area>op['skip_if_quadratic_above']:
                emit('quadratic_suffices_on_the_actual_samples',frame=j,margin=area)
                break
            D=design(X,N,op['r'],RG,op['width']);theta,margin,history=fit(D,RG,op)
            support,dX,dN,spectrum=full(X,N,op['r'],theta,RG,op['width'])
            if abs(support-D@theta).max()>1e-10:raise ArithmeticError('The physical potential and its design disagree')
            i=int(support.argmin());order=np.argsort(support)[:min(600,len(support))]
            lips=float(spectrum[-1]+(15/8)*sum(theta[6:])/op['width']);area=float(support[i])
            np.savez_compressed(out/f'inner-physical-flow-{j}-{group}.npz',theta=theta,active_points=order,margin=support,
                                gradient_X=dX,gradient_normal=dN,sources=sizes,iterations=np.asarray(history))
            emit('flow',frame=j,group=group,margin=area,base_eigenvalues=spectrum.tolist(),ridge_mass=float(theta[6:].sum()),
                 worst_point=i,position=X[i].tolist(),normal=N[i].tolist(),true_sampled_curvature_over_rim_grids=K,points=len(X),
                 dimensions=list(map(int,D.shape)),upper_hessian_bound=lips,initial_or_reference_unchanged=True,
                 continuous_tube_certified=False)
    emit('complete',new_surface_evaluations=0,old_spectral_systems=0)
if __name__=='__main__':main()
