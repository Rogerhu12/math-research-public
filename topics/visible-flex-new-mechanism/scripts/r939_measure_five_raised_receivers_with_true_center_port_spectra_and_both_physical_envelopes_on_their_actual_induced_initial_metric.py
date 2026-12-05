"""Apply the center splice fit to five actual moving annuli and measure the full material outer parallels."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r939_invert_a_center_bridge_and_evaluate_its_outer_parallel_as_one_physical_height_and_bearing_surface as outer
import r939_exchange_normalized_acceleration_witnesses_on_a_graded_center_bridge_with_all_three_true_angular_boundary_spectra as moving
import r939_recover_the_outer_parallel_and_its_exact_material_two_jet_by_two_bracketed_physical_inversions_with_local_convergence as recover
import r939_differentiate_the_complete_center_support_and_physical_bearing_envelopes_in_the_true_material_metric_of_a_widening_bridge as actual
p=outer.p
base=p.baseline
w=p.world

class Prior:
    def __init__(self,folder,ref):
        f=folder/ref['name'];raw=f.read_bytes()
        assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256']
        with np.load(f,allow_pickle=False) as a:
            self.controls=a['C'];lo,hi=a['heights']
        self.B=p.Basis(lo,hi,10,96);self.C=self.controls;self.basis=self.B
    def evaluate(self,z,t):
        B=self.basis
        return B.evaluate(self.controls,np.clip(z,B.z0,B.z1),t)[0]

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());q=cfg['moving_center_spectra']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='measuring the two materially clamped true grafts',worlds=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**kw):
        f=a.out/name;np.savez_compressed(f,**kw);d=f.read_bytes()
        return dict(name=name,bytes=len(d),sha256=hashlib.sha256(d).hexdigest())
    try:
        ref=cfg['native']['samples'];f=a.input/'native'/ref['name'];raw=f.read_bytes()
        assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256']
        with np.load(f,allow_pickle=False) as z:data=dict(z)
        r=.2997;L=1.68
        wide=p.ExtendedWide(data,cfg['shifted']['ring']);left=p.ports.Donor(wide,False,r)
        lo=q['native_center_top']+.003
        widths=q['widths'];times=cfg['velocity_motion']['times'];references={}
        doc.update(lower_cut=lo,widths=widths,recovered=cfg['physical_splice_return']['run']);write()
        for i,t in enumerate(times):
            rec=dict(time=t,layouts=[]);doc['worlds'].append(rec);write()
            try:
                body=w.Body(wide,t,L);m=w.previous.parent.smooth(t);body.H+=q['terminal_rise']*m
                donor=w.previous.donor;body.cap.cp=donor.source.Cap([body.S,body.H,body.q,body.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],donor.Identity(),0.,0.,0.)
                body.sp=w.Spindle(body.S,body.h,body.H,body.q)
                hi=body.H-body.S*body.h+(body.S*body.h-r)*np.cos(body.q/body.h+.012);right=p.SpindleCenter(body.sp,r)
                B=moving.boundary.Basis(lo,hi,q['angular_steps'],left,right,angles=q['true_port_angles'],modes=q['true_port_modes'])
                prior=Prior(a.input/'physical_splice_return',cfg['physical_splice_return']['net'+str(i)])
                limits=dict(r=r,world=1.4985+.29*m,slab=.740+.28*m)
                C,history=moving.fit(B,left,right,widths,prior,limits,q)
                bridge=recover.Bridge(B,C,left,right,body,r,widths);rec.update(cuts=[lo,hi],real_pole_height=body.H,
                    boundary_errors=B.error.tolist(),history=history,controls=save(f'moving-spectrum-center-{i}.npz',C=C,knots=B.t,cut=[lo,hi],hard_rows=B.coeff,real_pole=body.H))
                write()
                z=np.unique(np.r_[np.linspace(lo,hi,49),lo+widths[0]*np.linspace(.018,.982,31),hi-widths[1]*np.linspace(.032,.968,31)])
                zz,th=np.meshgrid(z,np.linspace(.003,np.pi/2-.002,89),indexing='ij')
                A=bridge.center(zz.ravel(),th.ravel());aa=np.hypot(1.,A[1]);qz=A[2]/aa**3;ix=int(np.argmax(qz))
                J=np.broadcast_to(np.eye(2),(len(qz),2,2))
                X,N,G,k,T,Y,c=base.geom(A,zz.ravel(),th.ravel(),r,J)
                rec.update(independent_center=dict(max_qz=float(qz.max()),rho_min=float(A[5].min()),min_two_sided_height_derivative=float(1-2*r*qz.max()),peak_qz=[float(zz.ravel()[ix]),float(th.ravel()[ix])],peak_outer_curvature=float(abs(k).max())),
                    direct_grid=save(f'graft-true-sections-{i}.npz',z=zz,theta=th,h=A,X=X,N=N,k=k));write()
                if np.min(1-r*qz)<=1.e-5:
                    rec['world_status']='Outer height folds in the independently sampled bridge';write();continue
                hx,hn=base.earlier.cloud(wide,body,data);cz=hx[:,2]-r*hn[:,2];belongs=(cz<=lo)|(cz>=hi);hard=hx[belongs],hn[belongs]
                for j,(nx,nu) in enumerate(q['layouts']):
                    x,u=np.meshgrid(np.unique(np.r_[np.linspace(0.,1.,nx),.008,.029,.053,.953,.981,.995]),2*np.pi*(np.arange(nu)+.23+.12*j)/nu,indexing='ij')
                    W,info=bridge.field(x,u);G=base.earlier.gram(W)
                    if i==0:references[j]=G.copy()
                    rel=base.earlier.relative(references[j],W) if j in references else None
                    score=base.earlier.old.earlier.energy.metrics(W,hard,r)
                    WL=wide.raw(np.full(u.shape[1],wide.ta),u[0]+body.beta)
                    WR=body.cap.upper(np.full(u.shape[1],L),u[0],L);scale=np.array([1,L,1,L*L,L,1])[:,None,None]
                    dx=[abs(W[:,at]-ref*scale).max(axis=(1,2)).tolist() for at,ref in ((0,WL),(-1,WR))]
                    row=dict(dims=x.shape,chart=info,relative_to_initial=rel,true_hard_six=dx,measure=score,
                             field=save(f'physical-height-outer-{i}-{j}.npz',W=W,x=x,u=u,G=G))
                    rec['layouts'].append(row);write()
                rec['world_status']='complete finite two-layout physical field'
                px=np.array([.36,.47,.61]);pu=np.array([.27,.54,1.02]);Y,check=bridge.field(px,pu)
                col=actual.radial_controls(B)[:,:,len(actual.radial_controls(B)[0,0])//2]
                V=actual.support_variations(Y,r,bridge,col[:,:,None])[:,:,:,0];eps=1.e-5
                baseC=bridge.C
                try:
                    bridge.C=baseC+eps*col;P0,_=bridge.field(px,pu)
                    bridge.C=baseC-eps*col;M0,_=bridge.field(px,pu)
                finally:bridge.C=baseC
                rec['envelope_directional_check']=abs((P0[:3]-M0[:3])/(2*eps)-V).max(axis=(1,2)).tolist()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                rec['world_status']='partial';rec['issue']=repr(e)
            write()
        doc.update(status='complete with per-world status',scope='The whole actual two-jet uses height and bearing on the outer surface. Directional radius and height controls are independently measured here; a sampled sign and a finite tensor do not certify a continuous closed family.');write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
