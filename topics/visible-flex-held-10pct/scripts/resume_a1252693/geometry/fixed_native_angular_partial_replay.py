"""Revalidate both paid original annular partials, including the location and frequency of the initial and remaining row defects."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,fl,assemble,restrict_or_lift
from fixed_native_angular_anchor import fixed_angular_anchor,digest,read,binary64_words


def run(a):
    field=a.center/'spectral-strong-return/field-001.npz';geom=a.center/'spectral-strong-return/geometry-001.json'
    shoulder=a.center/'spectral-strong-shoulder/shoulder/dirichlet-001';sm=read(shoulder/'summary.json')
    assert sm['solver_success'] and sm['fixed'] and digest(shoulder/'state.npz')==sm['raw_sha256'] and digest(shoulder/'physical.npz')==sm['quintic_sha256']
    g=read(geom);fl.RO=Q(1,100000);B=g['log_bernstein'];grid=fl.numerical([(Q(lo),Q(hi),list(map(Q,v))) for lo,hi,v in B])
    with np.load(field) as z:
        c=z['coefficients'];H=z['Hphysical'];u=z['y'].T;uv=z['dy'].T;t=z['x'];metric=z['geometry'].item()
    assert g==specification(B,c) and metric==metric_key(g)==sm['annular_metric'] and np.array_equal(sm['imposed_height'],H)
    field_sha=digest(field);assert field_sha=='a253c500ea999435c495987a3dfaebac133f944fa29f3475a798a2bca2e9233f'
    report={}
    for m,port_path,p in ((40,a.port40,a.m40),(48,a.port48,a.m48)):
        part=a.partials/str(m)/'angular-ring';attempts=read(part/'attempts.json');last=[v for v in attempts if v['success']][-1]
        assert not attempts[-1]['success'];Hnew=np.r_[H,np.zeros(m-len(H))]
        port=read(port_path);assert port['modes']==m and port['graph_sha256']==digest(port_path.with_name('graph.json.gz'))
        anchor,real=fixed_angular_anchor(p/'complete.json',p/'independent-cut/boundary.npz',field,Hnew,port,metric)
        md=Annulus(grid,Hnew.copy(),np.asarray(port['D']),512);install_background(md,c)
        md.U0[:]=anchor[0];md.P0[:]=anchor[1];md.J0[:]=anchor[2]
        X=np.c_[restrict_or_lift(u,m),restrict_or_lift(uv,m)]
        with np.load(part/'latest-homotopy.npz') as z:
            assert z['metric'].item()==metric and binary64_words(t)==binary64_words(z['x'])
            tau=float(z['fraction']);Y=np.c_[z['y'].T,z['dy'].T]
        assert tau==last['fraction'] and Y.shape==X.shape and t.shape==(977,)
        base,D0=assemble(md,t,X,1.);F,D=assemble(md,t,Y,1.);err=float(np.max(abs(F-(1-tau)*base)))
        assert min(D,D0)>0 and err<2e-9 and last['homotopy_residual'][-1]<2e-9
        def peak(F):
            k=2*m+1;B=F.reshape((len(t),2*k));i,j=np.unravel_index(np.argmax(abs(B)),B.shape)
            if j>=k and i==len(t)-1:return dict(value=float(B[i,j]),kind='boundary',boundary_index=int(j-k))
            index=int(j%k);mid=j>=k;time=(t[i]+t[i+1])/2 if mid else t[i]
            radius=md.background(np.asarray([time]))[0][0]
            return dict(value=float(B[i,j]),kind='midpoint' if mid else 'node',node=int(i),radius=float(radius),
                        equation='kinematic' if index<m else 'projected_Darboux',frequency=2*int(index+1 if index<m else index-m))
        report[m]=dict(checkpoint=digest(part/'latest-homotopy.npz'),attempts=digest(part/'attempts.json'),true_center=real['verified_original_native'],
            complete=digest(p/'complete.json'),port=digest(port_path),source_base=hashlib.sha256(binary64_words(base)).hexdigest(),
            rows=int(base.size),original_starting_peak=peak(base),actual_fraction=tau,original_remaining_peak=peak(F),offset_residual=err,
            archived_offset_residual=last['homotopy_residual'][-1],D0=D0,D=D)
    a.out.write_text(json.dumps(dict(source=digest(Path(__file__)),field=field_sha,metric=metric,levels=report),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('center','m40','m48','port40','port48','partials','out'):p.add_argument('--'+name,type=Path,required=True)
    run(p.parse_args())
