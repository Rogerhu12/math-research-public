"""Use all three-dimensional Hodge stresses, a free common modulus and true invariant area."""
import json
import math
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, distance
import r940_measure_the_two_true_harmonic_period_responses_to_area_normalized_world_shears_on_the_certified_rational_torus as stress
from r940_construct_two_degree_one_periodic_quartic_dirichlet_trials_on_all_exact_quintic_patches_of_the_certified_torus import trial_controls
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body

basis=stress.basis()
D0=9.4815804
R=.9482
n,m=96,32


def source():
    f=next(Path('saved-registered-inputs').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    return np.load(f)['J']


def controls(J,t):
    j=min(46,int(t));y=t-j
    a=body.control(J[j]);b=body.control(J[j+1])
    return ((1-y)*a+y*b).reshape(-1,6,6,3)


def entries(J,ts):
    areas=[];period=[];rows=[];darea=[];dets=[]
    for k,t in enumerate(ts):
        c=controls(J,t);_,u,d,_=trial_controls(c,n,m)
        data=stress.densities(c,u,d)
        area,M,dM,da=stress.quantities(data);z,B=stress.periods(M,dM)
        areas.append(area);period.append(z);rows.append(B);darea.append(da);dets.append(np.linalg.det(M))
        if k%8==0:print('TRUE HODGE STRESS',k,t,area,z.tolist(),np.linalg.svd(B,compute_uv=False),flush=True)
    return list(map(np.array,(areas,period,rows,darea,dets)))


def ray(v):
    return np.einsum('i,kij,j->k',v,basis,v,optimize=True)


def model(A,z,B,da,initial_rays,geometry):
    nt=len(A);start=z[0];cost=None
    # y phase world controls (ppm), hi, lo, free shared modulus (ppm), debt, initial log diameter change.
    nv=7*nt+4;common=7*nt;debt=common+2;diam=common+3
    def build():
        ii=[];jj=[];vv=[];rr=[];ei=[];ej=[];ev=[];er=[]
        def add(vec,b,eq=False):
            a,j,v,r=(ei,ej,ev,er) if eq else (ii,jj,vv,rr)
            for idx,val in vec.items():
                if val:a.append(len(r));j.append(idx);v.append(val)
            r.append(b)
        for t in range(nt):
            for k in range(2):
                add(dict([(7*t+j,B[t,k,j]) for j in range(5)]+[(common+k,-1)]),(start[k]-z[t,k])*1e6,True)
            for u in geometry[t]:
                q=ray(u)
                add(dict([(7*t+j,q[j]) for j in range(5)]+[(7*t+5,-1)]),0)
                add(dict([(7*t+j,-q[j]) for j in range(5)]+[(7*t+6,1)]),0)
            vec={7*t+5:1,7*t+6:-2,diam:1,debt:-1}
            for j in range(5):
                vec[7*t+j]=vec.get(7*t+j,0)+da[t,j]/2
                vec[j]=vec.get(j,0)-da[0,j]/2
            add(vec,-.5*np.log(A[t]/A[0])*1e6)
        if initial_rays is None:add({5:1,diam:-1},0)
        else:
            for direction,off in initial_rays:
                q=ray(direction);add(dict([(j,q[j]) for j in range(5)]+[(diam,-1)]),-off)
        def mat(i,j,v,rows):return sparse.csr_matrix((v,(i,j)),shape=(len(rows),nv))
        return mat(ii,jj,vv,rr),np.array(rr),mat(ei,ej,ev,er),np.array(er)
    c=np.zeros(nv);c[debt]=1.
    for t in range(nt):c[7*t+5]=1e-5;c[7*t+6]=-1e-5
    history=[]
    for it in range(8):
        au,bu,ae,be=build()
        sol=linprog(c,A_ub=au,b_ub=bu,A_eq=ae,b_eq=be,bounds=[(-16000.,16000.)]*nv,method='highs')
        if not sol.success:raise RuntimeError(sol.message)
        x=sol.x[:7*nt].reshape(nt,7);y=x[:,:5];err=0.
        for t in range(nt):
            vals,dirs=np.linalg.eigh(np.einsum('a,aij->ij',y[t],basis))
            err=max(err,x[t,6]-vals[0],vals[2]-x[t,5])
            if x[t,6]-vals[0]>1e-7:geometry[t].append(dirs[:,0])
            if vals[2]-x[t,5]>1e-7:geometry[t].append(dirs[:,2])
        history.append([float(sol.x[debt]),float(err)])
        if err<=.002:break
    return y,sol.x[common:common+2],history


def seed_dirs(nt):
    dirs=list(np.eye(3))
    i=np.arange(29)+.5;z=1-2*i/len(i);phi=i*math.pi*(3-math.sqrt(5))
    dirs+=list(np.column_stack((np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z)))
    return [list(dirs) for _ in range(nt)]


def far(J):
    v=J[0,:,:,0,0].reshape(-1,3)/body.Q
    x=v[ConvexHull(v).vertices];dd=distance.cdist(x,x)
    i,j=np.where(np.triu(dd)>9.46)
    dirs=(x[i]-x[j])/dd[i,j,None];offs=1e6*np.log(dd[i,j]/dd.max())
    # Use the verified original diameter as ceiling for the longest sampled pair.
    order=np.argsort(offs)[::-1];keep=[]
    for k in order:
        if all(abs(dirs[k]@p)<.999998 for p,q in keep):keep.append((dirs[k],offs[k]))
        if len(keep)>=96:break
    return keep


def eval_candidate(J,times,dy):
    A=[];P=[];dets=[];dims=[];sing=[];X0=None;XT=None;checks=[]
    for j,t in enumerate(times):
        c=controls(J,t);X=expm(np.einsum('k,kab->ab',dy[j]*1e-6,basis));p=c@X.T
        # Re-solve the true new variational material field at every station.
        _,u,d,_=trial_controls(p,n,m)
        dat=stress.densities(p,u,d,gauss=8)
        at,M,_,_=stress.quantities(dat)
        A.append(at);P.append(stress.periods(M));dets.append(np.linalg.det(M));sing.append(np.linalg.eigvalsh(X))
        if j in (0,len(times)//2,len(times)-1):
            A9,M9=stress.transformed(stress.densities(p,u,d,gauss=10),np.zeros((3,3)))
            checks.append([j,float(abs(A9-at)),float(np.max(abs(M9-M)))])
        if j==0:X0=X
        if j==len(times)-1:XT=X
    scale=np.sqrt(A[0]/np.asarray(A));sing=np.array(sing)
    r=R*scale*sing[:,0]**2/sing[:,2]
    p0=J[0,:,:,0,0].reshape(-1,3)/body.Q
    H=ConvexHull(p0@X0.T);di=distance.pdist((p0@X0.T)[H.vertices]).max()
    marks=np.array([1160,2696]);m0,m1=(p0@X0.T)[marks],((J[-1,:,:,0,0].reshape(-1,3)/body.Q)@XT.T)[marks]*scale[-1]
    macro=(np.linalg.norm(m1[1]-m1[0])-np.linalg.norm(m0[1]-m0[0]))/2
    d_up=D0*sing[0,2]
    pp=np.array(P)
    return dict(period_range=np.ptp(pp,axis=0).tolist(),
        period_extrema=[pp.min(0).tolist(),pp.max(0).tolist()],areas=[min(A),max(A)],scales=[min(scale),max(scale)],
        universal_transferred_reach=float(r.min()),universal_initial_diameter=float(d_up),
        uniform_transfer_margin=float(r.min()-d_up/10),initial_sampled_D=float(di),
        relaxed_margin_against_sampled_D=float(r.min()-di/10),marked_half_difference=float(macro),
        target_mark_threshold=.3*d_up,image_lower=(scale[-1]*sing[-1,0]*12.0651468-d_up)/2,
        max_trial_det_error=float(max(np.abs(np.asarray(dets)-1))),independent_quadrature=checks),pp,np.array(A),r


def main():
    tic=time.monotonic();J=source();time_nodes=np.arange(95)/2
    raw=entries(J,time_nodes)
    A,z,B,da,dt=raw
    np.savez_compressed('physical-hodge-and-area-stresses-on-the-original-thick-torus.npz',phase=time_nodes/80,
        area=A,period=z,period_response=B,area_response=da,trial_determinant=dt)
    y,center,log=model(A,z,B,da,None,seed_dirs(len(A)))
    yy,cm,lg=model(A,z,B,da,far(J),seed_dirs(len(A)))
    out=[];bundle={}
    for label,v,h,hist in [('singular_value',y,center,log),('true_initial_chord_directions',yy,cm,lg)]:
        q,pp,ar,r=eval_candidate(J,time_nodes,v)
        out.append(dict(mode=label,center_ppm=h.tolist(),lp=hist,peak_world_control_ppm=float(abs(v).max()),**q))
        bundle[label]=v;bundle['period_'+label]=pp;bundle['area_'+label]=ar;bundle['reach_'+label]=r
        print('NEW COMPLETE WORLD PASS',label,out[-1],flush=True)
    np.savez_compressed('actual-area-normalized-affine-torus-controls-and-hodge-trials.npz',phase=time_nodes/80,**bundle)
    result=dict(original_area=[A.min(),A.max()],original_period_range=np.ptp(z,axis=0).tolist(),
        minimum_response_singular=float(np.linalg.svd(B,compute_uv=False)[:,-1].min()),
        maximum_original_harmonic_trial_det_error=float(abs(dt-1).max()),candidates=out,elapsed=time.monotonic()-tic)
    Path('world-period-matching-on-the-equal-area-certified-torus.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
