"""Replay complete nodal elimination and its differential on the two saved annulus seeds and partials."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,fl,assemble,restrict_or_lift
from fixed_native_reduced_annulus import system,graph_jacobian,original_direction,blocks,CHUNK


def sha(p):
    with p.open('rb') as file:return hashlib.file_digest(file,'sha256').hexdigest()
def norm(a):return float(np.max(abs(a)))
def word(a):return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()


def run(a):
    rec=json.loads(a.replay.read_bytes());g=json.loads(a.geometry.read_bytes());assert sha(a.field)==rec['field']
    with np.load(a.field) as z:t=z['x'];H=z['Hphysical'];coef=z['coefficients'];base=z['y'].T;der=z['dy'].T
    assert len(t)==977 and metric_key(g)==rec['metric'] and g==specification(g['log_bernstein'],coef)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']]);levels={}
    for m in (40,48):
        k=2*m+1;note=rec['levels'][str(m)];pp=a.partials/str(m)/'angular-ring/latest-homotopy.npz';assert sha(pp)==note['checkpoint']
        phys=a.physical/str(m)/'high-native';bound=phys/'independent-cut/boundary.npz';full=phys/'complete.json'
        pay=json.loads(full.read_bytes());assert sha(full)==note['complete']
        rr=json.loads((bound.parent/'return.json').read_bytes());assert rr['verified'] and sha(bound)==rr['boundary_sha256'] and rr['metric']==rec['metric']
        md=Annulus(grid,np.r_[H,np.zeros(m-32)],np.zeros(m),512);install_background(md,coef)
        with np.load(bound) as z:md.U0[:]=z['U'];md.P0[:]=z['P'];assert z['source_field'].item()==rec['field']
        assert sha(phys/'physical.npz')==pay['full_analytic_matrix'] and pay['actual_cut']==sha(bound)
        with np.load(phys/'physical.npz') as ph:
            aJ=ph['assembled'];md.J0[:]=np.asarray(np.longdouble(.295)*np.vstack([aJ[2*m],aJ[:m]]),np.float64)
        a0=restrict_or_lift(base,m);v0=restrict_or_lift(der,m);B,D=assemble(md,t,np.c_[a0,v0],1.)
        assert word(B)==note['source_base'];B=B.reshape(len(t),2*k);N=len(t)
        with np.load(pp) as z:cases=[('seed',a0,v0,0.),('partial',z['y'].T,z['dy'].T,float(z['fraction']))]
        rng=np.random.default_rng(2026120248+m);dz=rng.normal(0,1,(N,k))
        freq=2*np.arange(1,m+1);dz/=np.r_[freq**2,1.,freq][None,:];dt=.137
        out={}
        for name,y,v,tau in cases:
            V,res,dom,node=system(md,t,y,tau,B);Fs,_=assemble(md,t,np.c_[y,V],1.);Fs=Fs.reshape(N,2*k)-(1-tau)*B
            assert dom>0 and max(norm(Fs[:,:k]),norm(Fs[:,k:]-res))<5e-13
            dV=np.empty_like(y)
            for i in range(0,N,CHUNK):
                sl=slice(i,i+CHUNK);G,gt=graph_jacobian(md,t[sl],y[sl],V[sl],B[sl,:k]);dV[sl]=(G@dz[sl,:,None])[:,:,0]+dt*gt
            errs=original_direction(md,t,y,V,dz,dV,tau,B,dt,0.)
            # The full midpoint and BC derivatives for this arbitrary direction need not vanish.
            # Compare them to finite differences separately, without a global QR.
            eps=2**-22
            vp,rp,_,_=system(md,t,y+eps*dz,tau+eps*dt,B)
            vm,rm,_,_=system(md,t,y-eps*dz,tau-eps*dt,B)
            dr=np.empty_like(y)
            for i,end,L,U,rhs,_,_ in blocks(md,t,y,V,tau,B,None):
                dr[i:end]=(L@dz[i:end,:,None]+U@dz[i+1:end+1,:,None])[:,:,0]-rhs[:,:,1]*dt
            jl,jr=md.bc_jac(y[0],y[-1]);dr[-1]=jl@dz[0]+jr@dz[-1]+B[-1,k:]*dt
            ve=norm((vp-vm)/(2*eps)-dV);re=norm((rp-rm)/(2*eps)-dr)
            assert errs['node'][1]<2e-13 and ve/max(1.,norm(dV))<2e-7 and re/max(1.,norm(dr))<2e-7
            out[name]=dict(tau=tau,total_original_rows=B.size,reduced_rows=res.size,physical_cut=sha(bound),full_analytic_matrix=pay['full_analytic_matrix'],original_assembled_normalized_slope=word(md.J0),full_source_base=word(B),domain=dom,
                     offset_reduced_rows=norm(res),all_original_graph_rows=norm(Fs),nodal_original_residual=node,
                     new_radial_derivative_minus_saved=norm(V-v),reduced_vs_original_retained_rows=norm(res-Fs[:,k:]),
                     trial_direction=[word(dz),dt],original_node_differential_reinsertion=errs['node'],
                     radial_derivative_max=norm(dV),radial_derivative_centered_difference_max=ve,
                     midpoint_endpoint_derivative_max=norm(dr),midpoint_endpoint_centered_difference_max=re)
            print(m,name,node,ve,re,flush=True)
        levels[m]=out
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),reduced_source=sha(Path(__file__).with_name('fixed_native_reduced_annulus.py')),
        replay=sha(a.replay),field=sha(a.field),geometry=sha(a.geometry),levels=levels),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','replay','partials','physical','out'):p.add_argument('--'+key,type=Path,required=True)
    run(p.parse_args())
