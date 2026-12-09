"""Use the geometric reach requirement itself to bound the unknown terminal similarity from below, by one true curvature in a material direction."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from flint import arb,ctx
from geometry import Basis
from directed_terminal_point import J,a,mob
from directed_nonuniform_world_motion import shift
from directed_endpoint_grams import Charts
from independent_registered_wide_torus import Wide
from physical_ridge_work import Surface,Ridge
from canonical_joint_normal import material,report

def principals(W,b):
    X=W[:,0];T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    g=T@T.transpose(0,2,1);A=np.linalg.inv(np.linalg.cholesky(g));B=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),N)
    k,U=np.linalg.eigh(A@B@A.transpose(0,2,1));q=1-2*X@b+np.sum(X*X,axis=1)*(b@b)
    c=q[:,None]*k-2*((N@b)-(b@b)*np.sum(X*N,axis=1))[:,None]
    return np.max(abs(c),axis=1)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=168
    w=Surface(p);z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    f=np.load(p/'moving_conformal_physical_maps_with_whole_area_integral_normalization.npz');b=f['parameter'][-1]
    ridge=Ridge(z['normals'],z['levels'],z['widths']);c=z['control'][0,-1]-z['control'][1,-1]
    fun=lambda q:principals(ridge.transformed(w.physical(1.,q),c),b)
    q=material((137,151),.471);base=fun(q);bad=q[np.argsort(base)[-12:]];grid=np.indices((3,3)).reshape(2,-1).T-1;h=.003
    for _ in range(7):
        t=(bad[:,None]+h*grid[None])%1;v=fun(t.reshape(-1,2)).reshape(len(bad),9);j=np.argmax(v,axis=1)
        bad=t[np.arange(len(j)),j];h*=.37
    q=bad[np.argmax(fun(bad))];nominal=float(fun(q[None])[0]);y=w.yjet(1.,q[None])[0][0]
    chart=Charts(p,1,Wide(p));b0=list(map(a,b))
    def evaluate(d):
        V=chart.eval(y,d,True)
        return mob(shift(V,z['normals'],z['levels'],z['widths'],c),b0)
    V=[evaluate(d) for d in ((1.,0.),(0.,1.),(1.,1.))]
    T=np.array([[u.d for u in row] for row in V[:2]],dtype=object)
    H=np.array([[u.h for u in row] for row in V],dtype=object)
    N=np.cross(T[0],T[1]);N=N/sum(x*x for x in N).sqrt();g=T@T.T
    v=H@N;B=np.array([[v[0],(v[2]-v[0]-v[1])/2],[(v[2]-v[0]-v[1])/2,v[1]]],dtype=object)
    centers=lambda A:np.array([[float(e.mid()) for e in row] for row in A])
    k,U=eigh(centers(B),centers(g));d=np.array([a(np.rint(e*2**30)/2**30) for e in U[:,np.argmax(abs(k))]],dtype=object)
    cur=abs(d@B@d)/(d@g@d);D=arb(263131654)/10**8
    s=(D*cur/10).lower();threshold=arb(980890501)/10**9;cap=arb(2634433801231)/10**12
    raw_chord=arb(28233002530466)/10**13
    out=dict(raw_seed=q.tolist(),registered_material_label=y.tolist(),physical_normal_curvature=str(cur),numerical_candidate=nominal,
        forced_terminal_scale_from_required_reach=str(s),certified_motion_scale_threshold=str(threshold),
        sufficient_to_cover_nonnegative_terminal_motion_interval=bool(s>threshold),image_lower_if_reach=str(((s*raw_chord-cap)/2).lower()),
        initial_diameter_strict_lower=str(D),directed_tangent=[str(z) for z in d],
        metric=[list(map(str,row)) for row in g],second_fundamental_form=[list(map(str,row)) for row in B])
    report(o,'physical-terminal-curvature-and-both-marked-scale-windows-at-required-torus-reach.json',out)
    print('directed terminal curvature forces scale at the problem reach',out,flush=True)

if __name__=='__main__':main()
