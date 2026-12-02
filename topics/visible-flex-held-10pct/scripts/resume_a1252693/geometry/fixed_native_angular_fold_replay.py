"""Reinsert both funded full-row arclength returns and their reconstructed preceding states into the original annular system."""
import argparse,hashlib,json,os,subprocess,sys,tempfile
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,fl,assemble,restrict_or_lift


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def word(a):return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()
def norm(a):return float(np.max(abs(a)))


def run(a):
    rec=read(a.replay);g=read(a.geometry);assert sha(a.field)==rec['field']
    with np.load(a.field) as z:t=z['x'];H=z['Hphysical'];coef=z['coefficients'];base=z['y'].T;der=z['dy'].T
    assert metric_key(g)==rec['metric'] and g==specification(g['log_bernstein'],coef)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']]);levels={}
    for m in (a.worker,):
        k=2*m+1;r=rec['levels'][str(m)]
        old=a.partials/str(m)/'angular-ring/latest-homotopy.npz';assert sha(old)==r['checkpoint']
        d=a.arcs/str(m)/'angular-ring/arc'
        pp=d/'latest-arc.npz';hist=read(d/'arc-history.json');src=read(d/'source.json');ini=read(d/'initial-tangent.json')
        acc=[x for x in hist if x['accepted']];last=acc[-1];prior=acc[-2]
        assert src['checkpoint']==sha(old) and src['field']==sha(a.field) and src['metric']==rec['metric']
        frozen_cloud={40:'3752a56ca08c82352de738d07f4b90acfcaae6e5bec0f6f014900925af696284',48:'55570909fdd5517c50f2c5e7673788535202fb709553eb6e8f11e0fbb001a950'}
        assert src['base_F_sha256']==frozen_cloud[m]
        phys=a.physical/str(m)/'high-native';bound=phys/'independent-cut/boundary.npz';rr=read(bound.parent/'return.json')
        assert sha(phys/'complete.json')==r['complete']==src['complete_native'] and rr['verified'] and sha(bound)==rr['boundary_sha256']==src['native_cut']
        md=Annulus(grid,np.r_[H,np.zeros(m-32)],np.zeros(m),512);install_background(md,coef)
        pay=read(phys/'complete.json');assert pay['actual_cut']==sha(bound) and pay['full_analytic_matrix']==sha(phys/'physical.npz')
        with np.load(bound) as z:md.U0[:]=z['U'];md.P0[:]=z['P']
        with np.load(phys/'physical.npz') as ph:
            aJ=ph['assembled'];md.J0[:]=np.asarray(np.longdouble(.295)*np.vstack([aJ[2*m],aJ[:m]]),np.float64)
        X=np.c_[restrict_or_lift(base,m),restrict_or_lift(der,m)]
        B,D0=assemble(md,t,X,1.);assert word(B)==src['base_F_sha256']
        with np.load(pp) as z:
            assert np.array_equal(z['x'],t) and z['metric'].item()==rec['metric'] and z['field'].item()==rec['field'] and z['native_cut'].item()==sha(bound)
            state=z['state'];tangent=z['tangent'];dt=float(z['dtau']);tau=float(z['tau']);num=int(z['step'])
        assert num==len(acc) and last==hist[-1] and last['tau']==tau and prior['tau']==last['from_tau'] and dt<0 and tau<0<prior['tau']
        # The saved normalized tangent is the exact last accepted secant up to binary64 arithmetic.
        length=(tau-prior['tau'])/dt;before=state-length*tangent;cross=state-(tau/dt)*tangent
        def check(Xs,s):
            F,D=assemble(md,t,Xs,1.);G=F-(1-s)*B;slot=int(np.argmax(abs(G)));i,p=divmod(slot,2*k)
            return dict(parameter=s,original_offset=norm(G),unforced_original=norm(F),D=D,
                        peak_node_or_cell=i,original_storage_row=p,
                        distance_from_initial_by_component=[norm(v) for v in np.split(Xs-X,[m,k,k+m],axis=1)])
        z0=check(before,prior['tau']);zz=check(state,tau);crossing=check(cross,0.)
        assert max(z0['original_offset'],zz['original_offset'])<2e-9 and min(z0['D'],zz['D'])>0
        assert ini['dtau_ds']>0 and min(q['predictor_dtau_ds'] for q in acc)<0
        levels[m]=dict(initial_source=sha(d/'source.json'),history=sha(d/'arc-history.json'),initial_tangent=sha(d/'initial-tangent.json'),
            state=sha(pp),independent_base_original_hash=word(B),cloud_base_original_hash=src['base_F_sha256'],previous_replay_base_hash=r['source_base'],full_analytic_normalized_slope=word(md.J0),paid_source_artifact=r['checkpoint'],start_tau=r['actual_fraction'],
            initial_parameter_tangent=ini['dtau_ds'],terminal_parameter_tangent=dt,attempts=len(hist),accepted=num,
            maximum_accepted_tau=max(q['tau'] for q in acc),minimum_accepted_tau=min(q['tau'] for q in acc),
            max_accepted_reported_offset=max(q['rows'][-1]['original_offset_rows'] for q in acc),
            smallest_accepted_D=min(q['rows'][-1]['domain'] for q in acc),original_rows=B.size,
            verified_previous=z0,verified_last=zz,secant_zero_predictor=crossing,
            full_stored_weighted_secant_length=length)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),field=sha(a.field),geometry=sha(a.geometry),replay=sha(a.replay),levels=levels),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','replay','partials','arcs','physical','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--worker',type=int,choices=[40,48])
    a=p.parse_args()
    if a.worker is not None:run(a)
    else:
        # Select two real math-kernel paths by their original cloud output words.
        with tempfile.TemporaryDirectory() as tmp:
            levels={}
            for m in (40,48):
                env=os.environ.copy();env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',OPENBLAS_CORETYPE='Haswell' if m==40 else 'SkylakeX')
                if m==40:env['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'
                else:env.pop('NPY_DISABLE_CPU_FEATURES',None)
                dest=Path(tmp)/f'{m}.json'
                cmd=[sys.executable,str(Path(__file__).resolve())]
                for key in ('field','geometry','replay','partials','arcs','physical'):cmd.extend(('--'+key,str(getattr(a,key))))
                subprocess.run(cmd+['--worker',str(m),'--out',str(dest)],env=env,check=True)
                raw=read(dest);levels.update(raw['levels'])
            raw['levels']=levels
            a.out.write_text(json.dumps(raw,indent=2)+'\n')
