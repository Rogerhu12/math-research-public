"""Validate the returned new H annulus and charge a fresh 1152-stage native port at every coefficient of its actual U."""
import argparse,subprocess,sys
from pathlib import Path
import numpy as np
import radial_native_successor as old
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,R,W,fl,assemble
from radial_m48_H_return import sha,read,word,put,peak,target

def source(a):
    rec,field,geom=old.roots(a);r=read(a.returned/'returned.json');regular=read(a.returned/'all-angle-regular.json')
    t,d,H=target(a.design);p=a.prior;n=read(p/'complete.json');chart=read(p/'chart/return.json');wire=a.original/'wire/final'
    native=a.original/'native';binding=read(native/'binding.json');prior_root=read(a.original/'original-root/return.json')
    assert rec['accepted'] and rec['target']==r['target']==sha(a.design/'target.json') and r['unforced']==sha(a.ring/'final.json')
    assert r['field']==sha(field)==rec['field_sha256']==a.field_sha and sha(geom)==rec['geometry_file_sha256']
    assert rec['history']==sha(a.returned/'history.json') and rec['levels_radial']=='level1' and rec['theta_modes']==48
    assert r['regular']==sha(a.returned/'all-angle-regular.json') and regular['field']==sha(field) and regular['original_unit']==r['unforced']
    assert regular['all_S_lower']['display']>0 and regular['all_D_lower']['display']>0
    assert n['verified'] and n['actual_native_at_annular_U'] and sha(p/'complete.json')==t['parent_native']
    assert sha(p/'annular-joint/joint-native-annulus.json')==rec['latest_nonlinear_anchor']['actual_joint']
    assert sha(native/'binding.json')==chart['native_binding']==prior_root['fresh_binding'] and binding['annulus_sha256']==t['parent_field']==n['field']
    assert sha(native/'graph.json')==chart['native_graph'] and chart['stages']==1152 and chart['modes']==48 and chart['mantissa_precision_bits']==113
    assert chart['source_root']==prior_root['root']==sha(a.original/'original-root/verified-state.npz')
    assert chart['root']==n['new_root']==sha(p/'chart/verified-state.npz') and chart['all_node_tangents']==n['all_node_tangents']==sha(p/'chart/node-tangents.npz')
    last=read(p/'chart/history.json')[-1];assert last['fresh_jacobian'] and last['norm']==max(last['blocks'].values())<1e-9 and min(last['A'],last['D'])>0
    pr=read(wire/'004.output.parallel.json');assert pr['success'] and pr['with_jacobian'] and pr['all_original_stage_payloads_verified'] and (pr['stages'],pr['modes'])==(1152,48)
    assert sha(wire/'004.output')==pr['complete_output']['sha256']==prior_root['final_original_output']==n['new_original_FJ']==chart['final_original_output']
    assert sha(wire/'004.input')==pr['original_input']['sha256']==chart['final_original_input']
    assert read(native/'runtime.json')['steps']==16 and rec['metric']==t['metric']==binding['annulus_geometry']==n['metric']
    with np.load(field) as z:
        x=z['x'];y=z['y'].T;v=z['dy'].T;coef=z['coefficients'];U=y[0,:48];scale=float(z['scale']);h=np.exp(-float(x[-1]))
        assert word(H)==word(z['Hphysical']) and z['R']==R and z['W']==W and z['geometry'].item()==t['metric'] and word(U)==rec['actual_U']==r['actual_U']
        sl,ss=z['slope'],z['second']
    g=read(geom);assert metric_key(g)==t['metric'] and g==specification(g['log_bernstein'],coef)
    data=g['log_bernstein'];fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(hh),list(map(Q,c))) for l,hh,c in data])
    md=Annulus(mesh,H.copy(),np.zeros(48),512);install_background(md,coef)
    cut=p/'independent-cut/boundary.npz';crc=read(cut.with_name('return.json'))
    assert n['actual_cut']==sha(cut)==crc['boundary_sha256'] and crc['verified_nonlinear_deep'] and crc['saved_root']==chart['root']
    with np.load(cut) as z:
        md.U0[:]=z['U'];md.P0[:]=z['P'];assert word(md.U0)==word(binding['normalized_U']) and z['geometry'].item()==t['metric']
    assert sha(p/'physical.npz')==n['full_analytic_matrix']==d['true_port_J']==rec['latest_nonlinear_anchor']['true_port_J']
    with np.load(p/'physical.npz') as z:A=z['assembled'];md.J0[:]=np.asarray(np.longdouble(R)*np.vstack((A[96],A[:48])),np.float64)
    assert word(md.J0)==rec['latest_nonlinear_anchor']['normalized_J']
    F,D=assemble(md,x,np.c_[y,v],1.);fr=F.reshape(len(x),194);dist=peak(U-md.U0);dom=md.background(x[-1:])[2][0]
    rowfile=a.ring/'original-all-rows.npz'
    assert sha(rowfile)==rec['original_row_archive']
    with np.load(rowfile) as z:
        archived=z['all_original_F']
        assert archived.shape==fr.shape and word(z['x'])==word(x) and z['target'].item()==rec['target'] and z['field'].item()==a.field_sha
    assert word(archived)==rec['all_original_words'] and peak(archived)==rec['original_node_mid_boundary_residual']<2e-9
    assert peak(F)<2e-9 and D>0 and F.size==910442 and peak(fr-archived)<2e-12

    assert word(sl)==word(W*y[-1,48:]) and word(ss)==word(W/R*(v[-1,48:]+dom*y[-1,48:])) and dist==rec['new_U_distance'] and dist>0
    assert h==binding['h'] and R*h==binding['physical_ri'] and 1.1*h*W==binding['physical_w']
    lo,hi=old.fixed_cut_interval(Q(data[-1][1]));assert max(abs(Q(R*h)-lo),abs(Q(R*h)-hi))/lo<Q(2,10**14)
    l,rr,cc=data[0];cc=list(map(Q,cc));wid=Q(rr)-Q(l);assert Q(l)==0 and cc[0]==fl.AA==Q(1.1)*Q(W)/Q(R)
    assert 5*(cc[1]-cc[0])/wid==-fl.AA and 20*(cc[2]-2*cc[1]+cc[0])/wid**2==fl.AA
    newH=U*R*binding['physical_w']
    cs=dict(annulus_sha256=sha(field),annulus_geometry=t['metric'],annulus_scale=scale,normalized_U=U.tolist(),h=h,
        physical_ri=R*h,physical_w=binding['physical_w'],computational_H=newH.tolist(),height_physical=(h*newH).tolist(),
        template=old.CONFIG,graph=old.GRAPH,angular_modes=48,actual_graph=binding['actual_graph'],accepted_geometry=sha(geom))
    replay=dict(field=sha(field),geometry=sha(geom),root_file=sha(a.ring/'final.json'),metric=t['metric'],order=48,level='level1',
        radial_nodes=len(x),all_original_rows=word(F),signed_original_rows=sha(rowfile),signed_original_max=peak(archived),maximum_replay_change=peak(fr-archived),original_rows=F.size,original_physical_residual=peak(F),original_node=peak(fr[:,:97]),
        original_mid=peak(fr[:-1,97:]),original_boundary=peak(fr[-1,97:]),original_D=D,actual_outer_H=word(H),actual_outer_slope=word(sl),
        actual_outer_second=word(ss),new_normalized_U=word(U),new_U_distance=dist,old_affine_P_error=peak(y[0,48:]-(md.P0+md.J0@(U-md.U0))),
        normalized_J=word(md.J0),prior_high_complete=sha(p/'complete.json'),prior_high_cut=sha(cut),actual_regular_return=sha(a.returned/'returned.json'))
    return cs,replay,chart,binding

def main(a):
    a.modes=48;a.level='level1';a.ring=a.returned/'unforced';a.field_sha=read(a.ring/'final.json')['field_sha256']
    a.out.mkdir(parents=True,exist_ok=True);old.source=source
    if a.phase=='prepare':old.prep(a)
    elif a.phase=='solve':old.solve(a)
    elif a.phase in ('chart','physical'):old.finish(a)
    elif a.phase=='joint':
        _,prior,_,_=source(a);assert prior==read(a.out/'annulus-replay.json')
        root=read(a.ring/'final.json');log=read(a.returned/'history.json')
        assert log[-1]['goal']==1. and log[-1]['all_row_words']==root['all_original_words']
        n=read(a.out/'complete.json');chart=read(a.out/'chart/return.json');cut=a.out/'independent-cut/boundary.npz'
        cr=read(cut.with_name('return.json'));rr=read(a.out/'original-root/return.json');native=a.out/'native';binding=read(native/'binding.json')
        assert n['verified'] and n['actual_native_at_annular_U'] and n['field']==a.field_sha==binding['annulus_sha256']
        assert sha(native/'binding.json')==rr['fresh_binding']==chart['native_binding'] and n['original_root']==rr['root']==chart['source_root']
        assert sha(a.out/'wire/final/004.output')==n['new_original_FJ']==rr['final_original_output']==chart['final_original_output']
        assert cr['verified_nonlinear_deep'] and cr['bound_native_J']==sha(a.out/'jets/jets.json') and cr['source_input']==sha(a.out/'jets/state.json')
        assert n['new_root']==sha(a.out/'chart/verified-state.npz')==chart['root']==cr['saved_root'] and sha(cut)==cr['boundary_sha256']==n['actual_cut']
        assert sha(a.out/'chart/node-tangents.npz')==n['all_node_tangents']==chart['all_node_tangents'] and chart['mantissa_precision_bits']==113
        assert cr['root_blocks']==chart['original_blocks'] and max(cr['root_blocks'].values())<1e-9 and min(cr['min_A'],cr['min_D'])>0
        field=a.ring/root['field'];geometry=a.ring/root['geometry'];g=read(geometry)
        with np.load(field) as z:H=z['Hphysical'];x=z['x'];y=z['y'].T;v=z['dy'].T;coef=z['coefficients']
        fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']])
        md=Annulus(mesh,H.copy(),np.zeros(48),512);install_background(md,coef)
        with np.load(cut) as z:
            md.U0[:]=z['U'];md.P0[:]=z['P']
            assert word(md.U0)==word(y[0,:48])==word(binding['normalized_U'])==n['fresh_U'] and z['source_field'].item()==a.field_sha
        assert sha(a.out/'physical.npz')==n['full_analytic_matrix']
        with np.load(a.out/'physical.npz') as z:
            A=z['assembled'];assert A.shape==(146,48);md.J0[:]=np.asarray(np.longdouble(R)*np.vstack((A[96],A[:48])),np.float64)
        F,D=assemble(md,x,np.c_[y,v],1.);F=F.reshape(len(x),194);assert F.size==910442 and D>0
        with np.load(a.ring/'original-all-rows.npz') as z:arch=z['all_original_F']
        inner=peak(y[0,48:]-md.P0);assert abs(inner-n['actual_new_nonlinear_p_gap'])<1e-15
        distributed=peak(F[:-1]-arch[:-1]);last_node=peak(F[-1,:97]-arch[-1,:97])
        assert max(distributed,last_node)<2e-12
        out=a.out/'annular-joint';out.mkdir();transport=out/'cut-transport.json'
        subprocess.run([sys.executable,str(old.G/'cut_transport.py'),'--field',str(field),'--geometry',str(geometry),
            '--binding',str(native/'binding.json'),'--jets',str(a.out/'jets/jets.json'),'--out',str(transport)],check=True)
        ok=peak(F)<2e-9
        put(out/'joint-native-annulus.json',dict(original_annulus_and_nonlinear_native_accepted=ok,metric=root['metric'],order=48,level='level1',field=a.field_sha,
            independent_new_U=word(md.U0),native_complete=sha(a.out/'complete.json'),native_analytic_cut=sha(cut),physical_two_jet_transport=sha(transport),
            fresh_normalized_p_mismatch=inner,original_annular_residual=peak(F),original_annular_D=D,all_original_annular_rows=F.size,
            all_original_row_words=word(F),paid_ring_original_rows=root['original_row_archive'],distributed_word_change_max=distributed,
            final_node_change_max=last_node,changed_inner_boundary=peak(F[-1,97:]-arch[-1,97:]),original_native_rows=n['original_native_rows'],
            actual_native_residual=max(cr['root_blocks'].values()),actual_native_A=cr['min_A'],actual_native_D=cr['min_D']))
        if not ok:raise ArithmeticError('Actual new nonlinear native boundary does not meet the original annulus tolerance')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--phase',required=True,choices=('prepare','solve','chart','physical','joint'))
    for name in ('design','returned','prior','original','out'):p.add_argument('--'+name,type=Path,required=True)
    for name in ('template','chord','factory','port','prefix-port'):p.add_argument('--'+name,type=Path)
    p.add_argument('--workers',type=int,default=4,choices=(1,2,3,4));main(p.parse_args())
