"""Lift one verified positive 4693-node Hermite return to its true nested 9012 grid, retaining all physical model inputs."""
import argparse
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from affine_macro_model import install_background
from annulus_lobatto import Annulus,Q,R,fl,assemble
from fixed_native_annulus_multiplier import metric_bounds,exact
from fixed_native_reduced_annulus import system
from radial_paid_return import replay,sha,read,word,put,peak

def screen(t,y,v,upper):
    """Floating-point Bernstein/angle interpolation screen, followed by a separate exact check at the final return."""
    m=(y.shape[1]-1)//2
    j=np.arange(m+1);theta=np.pi*np.arange(513)/512
    C=np.cos(j[:,None]*theta);h=np.diff(t)[:,None]/3
    low=high=None
    for i in range(0,len(t)-1,96):
        sl=slice(i,min(i+96,len(t)-1));right=slice(sl.start+1,sl.stop+1)
        for z in (y[sl],y[sl]+h[sl]*v[sl],y[right]-h[sl]*v[right],y[right]):
            for E in (1.,(1+upper[sl]**2)[:,None]):
                c=z[:,m:].copy();c[:,0]+=1;c[:,1:]-=4*j[1:]**2*E*z[:,:m]
                vals=c@C
                tail=(abs(c)@j**2)*(np.pi/512)**2/8
                a=float(np.min(np.min(vals,axis=1)-tail));b=float(np.max(np.max(vals,axis=1)+tail))
                low=a if low is None else min(a,low);high=b if high is None else max(b,high)
    return [low,high]

def prepare(a):
    proof=read(a.regular);ring=a.ring;rec=read(ring/'final.json');m=rec['theta_modes'];k=2*m+1
    assert rec['levels_radial']=='level1' and proof['field']==rec['field_sha256']==a.field
    assert proof['original_unit']==sha(ring/'final.json') and proof['all_S_lower']['display']>0 and proof['all_D_lower']['display']>0
    previous=replay(ring,a.prior,a.field)
    geo=read(ring/rec['geometry']);old=ring/rec['field']
    with np.load(old) as z:
        t0=z['x'];y0=z['y'].T;v0=z['dy'].T;H=z['Hphysical'];coef=z['coefficients']
    grid=read(a.grid.with_suffix('.json'));assert sha(a.grid)==grid['npz']==read(ring/'original-radial/source.json')['grid_file']
    with np.load(a.grid) as z:
        assert word(t0)==word(z['level1'])==grid['levels']['level1']['sha256'];t=z['level2']
    assert word(t)==grid['levels']['level2']['sha256'] and len(t)==9012 and len(t0)==4693 and np.all(np.diff(t)>0)
    idx=np.searchsorted(t,t0);assert word(t[idx])==word(t0)
    pp=CubicHermiteSpline(t0,y0,v0);y=pp(t);v=pp(t,1);y[idx]=y0;v[idx]=v0
    assert word(y[idx])==word(y0) and word(v[idx])==word(v0)
    fl.RO=Q(1,100000)
    base=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in geo['log_bernstein']])
    model=Annulus(base,H.copy(),np.zeros(m),512);install_background(model,coef)
    with np.load(a.prior/'independent-cut/boundary.npz') as z:model.U0[:]=z['U'];model.P0[:]=z['P']
    with np.load(a.prior/'physical.npz') as z:
        A=z['assembled'];model.J0[:]=np.asarray(np.longdouble(R)*np.vstack([A[2*m],A[:m]]),np.float64)
    assert word(model.J0)==previous['normalized_J'] and word(H)==previous['actual_outer_H']
    F,D=assemble(model,t,np.c_[y,v],1.);B=F.reshape(len(t),2*k).copy();B[-1,k:]=0.
    upper=np.array([float(q) for q in metric_bounds(geo,t,exact(base[0]))])
    vtrue,res,dd,node=system(model,t,y,0.,B);a0=screen(t,y,vtrue,upper)
    initial=dict(script=sha(Path(__file__)),positive_L1_certificate=sha(a.regular),old_root=previous['root_file'],
        original_L1_rows=previous['original_rows'],original_L1_residual=previous['original_physical_residual'],L1_field=sha(old),
        geometry=previous['geometry'],metric=previous['metric'],old_native=previous['prior_high_complete'],old_cut=previous['prior_high_cut'],
        native_J=previous['normalized_J'],outer_height=word(H),order=m,grid=sha(a.grid),new_grid_words=word(t),old_grid_words=word(t0),
        new_radial_nodes=len(t),inherited_old_nodes=len(t0),exact_old_state_words=word(y[idx]),exact_old_derivatives_words=word(v[idx]),
        all_new_original_rows=F.size,nonlinear_residual=peak(F),node_residual=peak(B[:,:k]),midpoint_residual=peak(B[:-1,k:]),
        boundary_residual=peak(F.reshape(len(t),2*k)[-1,k:]),all_unforced_rows=word(F),forcing=word(B),boundary_forcing=peak(B[-1,k:]),
        original_D=D,tau_zero_node_graph_error=node,tau_zero_gradient_change=peak(vtrue-v),tau_zero_remaining=peak(res),
        tau_zero_D=dd,tau_zero_S_screen=a0)
    assert a0[0]>0 and min(D,dd)>0 and max(node,peak(res))<1e-10 and initial['boundary_forcing']==0.
    return model,t,y,vtrue,B,upper,initial

def arguments():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('ring','prior','grid','regular','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--field',required=True);return p

if __name__=='__main__':
    a=arguments().parse_args();put(a.out,prepare(a)[-1])
