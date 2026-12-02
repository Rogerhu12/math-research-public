"""Differentiate the returned 4693-node annulus in every physical Dirichlet height at the newly evaluated nonlinear native port."""
import argparse
from pathlib import Path
import numpy as np
from affine_macro_model import install_background,metric_key,specification
from annulus_lobatto import Annulus,Q,R,W,fl,assemble,physical,interpolated
from annulus_node_nullspace import correction
from radial_paid_return import read,sha,word,put,peak

def model_at(ring,native):
    rec=read(ring/'final.json');n=read(native/'complete.json');joint=read(native/'annular-joint/joint-native-annulus.json')
    replay=read(native/'annulus-replay.json');cut=native/'independent-cut/boundary.npz';f=ring/rec['field'];g=ring/rec['geometry']
    assert n['verified'] and n['actual_native_at_annular_U'] and joint['original_annulus_and_nonlinear_native_accepted']
    assert n['field']==joint['field']==replay['field']==sha(f)==rec['field_sha256'] and n['metric']==rec['metric']==joint['metric']
    assert rec['accepted'] and [rec]==read(ring/'history.json') and rec['levels_radial']==n['level']=='level1' and rec['radial_nodes']==4693
    assert sha(native/'complete.json')==joint['native_complete'] and sha(native/'annular-joint/cut-transport.json')==joint['physical_two_jet_transport']
    assert replay['root_file']==sha(ring/'final.json') and sha(g)==rec['geometry_file_sha256']==replay['geometry']
    c=read(cut.with_name('return.json'));src=read(native/'fresh-native-input.json');chart=read(native/'chart/return.json')
    assert c['verified_nonlinear_deep'] and c['boundary_sha256']==sha(cut)==n['actual_cut']==joint['native_analytic_cut']
    assert sha(native/'chart/node-tangents.npz')==chart['all_node_tangents']==n['all_node_tangents']
    assert sha(native/'chart/verified-state.npz')==chart['root']==n['new_root']==c['saved_root'] and chart['mantissa_precision_bits']==113
    assert sha(native/'jets/jets.json')==c['bound_native_J'] and sha(native/'jets/state.json')==c['source_input']
    assert sha(native/'physical.npz')==n['full_analytic_matrix'] and sha(native/'fresh-native-input.json')==n['fresh_native_input']
    m=n['order'];assert m==rec['theta_modes'] and m in (40,48)
    with np.load(f) as z:
        t=z['x'];y=z['y'].T;v=z['dy'].T;coef=z['coefficients'];H=z['Hphysical'];sl=z['slope'];ss=z['second']
        assert z['geometry'].item()==n['metric'] and float(z['R'])==R and float(z['W'])==W
    assert word(y[0,:m])==joint['independent_new_U']==n['fresh_U']==src['normalized_U']
    assert word(H)==n['imposed_H']==replay['actual_outer_H'] and [float(x).hex() for x in H]==rec['target_height_hex']
    gm=read(g);assert metric_key(gm)==n['metric'] and gm==specification(gm['log_bernstein'],coef)
    fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in gm['log_bernstein']])
    md=Annulus(mesh,H.copy(),np.zeros(m),512);install_background(md,coef)
    with np.load(cut) as z:
        assert z['geometry'].item()==n['metric'] and z['source_field'].item()==sha(f)
        md.U0[:]=z['U'];md.P0[:]=z['P']
    with np.load(native/'physical.npz') as z:
        A=z['assembled'];assert A.shape==(3*m+2,m)
        md.J0[:]=np.asarray(np.longdouble(R)*np.vstack((A[2*m],A[:m])),np.float64)
    F,D=assemble(md,t,np.c_[y,v],1.);dom=md.background(t[-1:])[2][0]
    assert D>0 and peak(F)<2e-9 and abs(peak(F)-joint['original_annular_residual'])<2e-12
    assert word(md.U0)==word(y[0,:m]) and abs(peak(y[0,m:]-md.P0)-joint['fresh_normalized_p_mismatch'])<1e-16
    assert word(sl)==word(W*y[-1,m:]) and word(ss)==word(W/R*(v[-1,m:]+dom*y[-1,m:]))
    binding=dict(source=sha(Path(__file__)),field=sha(f),metric=n['metric'],geometry=sha(g),accepted_ring=sha(ring/'final.json'),
                 actual_joint=sha(native/'annular-joint/joint-native-annulus.json'),native=sha(native/'complete.json'),
                 native_root=n['new_root'],cut=sha(cut),actual_FJ=n['new_original_FJ'],actual_T=n['all_node_tangents'],
                 true_port_J=sha(native/'physical.npz'),normalized_J=word(md.J0),prior_normalized_J=replay['normalized_J'],
                 terminal_H=word(H),U=word(md.U0),unforced_rows=F.size,unforced_words=word(F),unforced_max=peak(F),D=D)
    return md,t,y,v,sl,ss,binding

def per_column(md,t,y,v,z,zp):
    """Independently reinsert all homogeneous tangent columns into each literal original unscaled row."""
    n,k=y.shape;m=md.M;h=np.diff(t);ym,vm=interpolated(y,v,h,.5)
    report={}
    for part,tt,yy,vv in [('node',t,y,v),('midpoint',(t[1:]+t[:-1])/2,ym,vm)]:
        ma=np.zeros(m);mg=np.zeros(m)
        for i in range(0,len(tt),12):
            end=min(len(tt),i+12);s=slice(i,end);r=slice(i+1,end+1)
            _,_,fy,fv=physical(md,tt[s],yy[s],vv[s],True)
            if part=='node':terms=[(fy,z[s]),(fv,zp[s])]
            else:
                d=h[s,None,None];terms=[(fy/2-1.5*fv/d,z[s]),(fy/2+1.5*fv/d,z[r]),
                                        (d*fy/8-fv/4,zp[s]),(-d*fy/8-fv/4,zp[r])]
            value=sum(a@b for a,b in terms);mag=sum(abs(a)@abs(b) for a,b in terms)
            ma=np.maximum(ma,np.max(abs(value),axis=(0,1)));mg=np.maximum(mg,np.max(mag,axis=(0,1)))
        rel=ma/np.maximum(mg,1e-300);report[part]=dict(absolute=ma.tolist(),block_backward=rel.tolist())
    jl,jr=md.bc_jac(y[0],y[-1]);target=np.zeros((k,m));target[:m]=np.eye(m)/(R*W)
    ma=np.max(abs(jl@z[0]+jr@z[-1]-target),axis=0)
    mg=np.max(abs(jl)@abs(z[0])+abs(jr)@abs(z[-1])+abs(target),axis=0)
    report['boundary']=dict(absolute=ma.tolist(),block_backward=(ma/np.maximum(mg,1e-300)).tolist())
    if not all(np.isfinite(z['absolute']).all() and max(z['block_backward'])<1e-8 for z in report.values()):
        raise ArithmeticError('At least one original tangent column fails blockwise residual reinsertion')
    return report

def main(a):
    md,t,y,v,sl,ss,bind=model_at(a.ring,a.native);m=md.M;k=y.shape[1];a.out.mkdir(exist_ok=False,parents=True)
    put(a.out/'center.json',bind)
    if a.preflight:return
    columns=correction(md,t,np.c_[y,v],1.,outer_directions=np.eye(m))
    # The extra column is the Newton residual correction and is excluded from dY/dH.
    z=columns[:,:k,1:];zp=columns[:,k:,1:];checks=per_column(md,t,y,v,z,zp)
    put(a.out/'original-columns.json',checks)
    A=md.background(t[-1:])[2][0];ds=W*z[-1,m:];ds2=W/R*(zp[-1,m:]+A*z[-1,m:])
    J=np.vstack((ds[1:],ds2[1:],ds[:1],ds2[:1],np.eye(m)));value=np.r_[sl[1:],ss[1:],sl[0],ss[0],md.H]
    assert peak(md.J0@z[0,:m]-z[0,m:])<1e-7*max(1.,peak(z[0,m:])) and peak(z[-1,:m]/(1/(R*W))-np.eye(m))<1e-6
    path=a.out/'outer-dn.npz'
    np.savez_compressed(path,physical_H=md.H,slope=sl,second=ss,J=J,value=value,inner_height_transfer=md.ri*md.wi*z[0,:m],
         angles=2*np.arange(1,m+1),radius=R,background_slope=W,background_second=0.,field=bind['field'],metric=bind['metric'],
         inner_boundary=bind['cut'],nonlinear_deep=True)
    allcols=a.out/'all-annular-H-columns.npz';np.savez_compressed(allcols,x=t,dY=z,dV=zp,source=sha(a.out/'center.json'))
    put(path.with_suffix('.json'),dict(packet=sha(path),source_field=bind['field'],modes=m,metric=bind['metric'],deep_boundary=bind['cut'],
        verified_nonlinear_deep=True,center=sha(a.out/'center.json'),per_column_original_replay=sha(a.out/'original-columns.json'),
        all_columns=sha(allcols),new_native_analytic_J=bind['true_port_J'],original_equations_per_column=bind['unforced_rows'],
        maximum_original_blockwise_backward=max(max(v['block_backward']) for v in checks.values())))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('ring','native','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--preflight',action='store_true');main(p.parse_args())
