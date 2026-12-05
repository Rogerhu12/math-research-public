"""Measure real finite changes of the lowered-pole family against its unchanged initial induced tensor."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r939_read_sixteen_moving_center_bridges_after_lowering_the_terminal_pole_and_transporting_each_complete_physical_height_field as prior
import r939_exchange_the_sharp_two_sided_rolling_curvature_window_with_the_actual_area_stretches_and_ordered_ball_witnesses_of_the_lowered_pole_family as sharp
timing=prior.timing;before=prior.before;base=prior.base;old=sharp.old

class Adjusted(old.recover.Bridge):
    def __init__(self,src,P,v):
        self.__dict__.update(src.__dict__);self.src=src;self.P=P;self.v=v
    def center(self,z,t):return self.src.center(z,t)+self.P.evaluate(z,t,self.v)

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());q=cfg['sharp_control'];ret=cfg['pose_return']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='fitting',source_run=ret['run'],directions=[],candidates=[],readings=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**v):
        f=a.out/name;np.savez_compressed(f,**v);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        pin=cfg['joint_return'];mr=cfg['moment_return'];r=q['radius'];am=cfg['time_transfer']['amplitude']
        def prev(slot,key):return before.read(a.input/slot,cfg[slot][key])
        native=prev('native','samples');nets=[prev('joint_return','net'+str(i)) for i in range(5)]
        acc=[prev('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=prior.transport.Family(native,cfg['shifted']['ring'],nets,acc,cfg['moving_center_spectra'],am,cfg['pose_transport'])
        work=prev('moment_return','initial_work');held=prev('pose_return','initial');C=[];states={}
        for idx in range(2,17,2):
            t=idx/16;br,lab,_=F.field(t);P=sharp.Space(br);f=prev('pose_return','mat'+str(idx));cc=prev('pose_return','center'+str(idx))
            z,theta,H=cc['z'],cc['theta'],cc['h']
            hx,hn=base.earlier.cloud(F.wide,br.body,native);cz=hx[:,2]-F.r*hn[:,2];ok=(cz<=br.B.z0)|(cz>=br.B.z1)
            # Thin both independent axes for the working exchange. The full saved layout remains the continuous-time trial read.
            iz,ip=np.unique(z),np.unique(theta)
            keep=np.isin(z,np.r_[iz[::2],iz[-1]])&np.isin(theta,np.r_[ip[::2],ip[-1]])
            c,hist=sharp.direction(br,z[keep],theta[keep],H[:,keep],f,work['G'],(hx[ok],hn[ok]),r,q['passes'])
            if not C:C.append(np.zeros_like(c))
            C.append(c);doc['directions'].append(dict(time=t,trace=hist,maximum_abs_shape=float(abs(c[:P.size]).max()),maximum_abs_label=float(abs(c[P.size:]).max())));write()
        coef=np.array(C);doc['coefficient_field']=save('joint-sharp-curvature-physical-and-two-label-field.npz',coeff=coef,t=np.arange(9)/8)
        def coeff(t):
            j=min(int(8*t),7);x=8*t-j;x=x**3*(10-15*x+6*x*x)
            return (1-x)*coef[j]+x*coef[j+1]
        for ti in sorted(set(list(range(2,33,2))+q['held_time_32'])):
            t=ti/32;br,lab,st=F.field(t);P=sharp.Space(br);c=coeff(t)
            if ti%2==0:
                f=prev('pose_return','center'+str(ti//2));z,u,H=f['z'],f['theta'],f['h']
            else:
                z,u=prior.meas.planes(br.B,F.r,br.widths,True);u=np.where((u>0)&(u<np.pi/2),u+.000719, u)
                H=br.center(z,u)
            D=P.evaluate(z,u,c[:P.size])
            choices=[]
            for alpha in q['amplitudes']:
                V=H+alpha*D;ex,turn,rho=sharp.geometry(V,1/(F.r+r),F.r)
                c0=before.sample(V,z,u)
                choices.append(dict(amplitude=alpha,peak=c0['peak'],site=c0['site'],min_rho=float(rho.min()),max_turn=float(turn.max()),sharp_violation=float(ex.max())))
            doc['candidates'].append(dict(time=t,source=st,choices=choices));states[ti]=(br,P,lab,c);write()
        legal=[]
        for cap in q['amplitudes']:
            rows=[next(v for v in h['choices'] if v['amplitude']==cap) for h in doc['candidates']]
            if min(v['min_rho'] for v in rows)>.00002 and max(v['max_turn'] for v in rows)<.995/F.r:
                legal.append((max(v['sharp_violation'] for v in rows),max(v['peak'] for v in rows),cap))
        doc['admissible_sampled_amplitudes']=legal
        if not legal:doc.update(status='complete without a regular finite correction');write();return
        dose=min(legal)[2];doc['used_amplitude']=dose
        for ti in (4,8,12,16,20,24,28,32):
            b,P,lab,c=states[ti];br=Adjusted(b,P,dose*c[:P.size]);row=dict(time=ti/32,layouts=[]);doc['readings'].append(row);write()
            hx,hn=base.earlier.cloud(F.wide,br.body,native);cz=hx[:,2]-F.r*hn[:,2];ok=(cz<=br.B.z0)|(cz>=br.B.z1)
            for j,f in enumerate((work,held)):
                x,u=f['x'],f['u'];A,margin=old.geom.labels.material(x,u,dose*c[P.size:])
                try:
                    W,chart=prior.field(br,lab,A[0,0].reshape(x.shape),A[1,0].reshape(u.shape));W=old.geom.labels.pull(W,A)
                    G=base.earlier.gram(W);metric=base.earlier.relative(f['G'],W)
                    m=base.earlier.old.earlier.energy.metrics(W,(hx[ok],hn[ok]),r)
                    Q=br.body;left=F.wide.raw(np.full(len(u[0]),F.wide.ta),u[0]+Q.beta);right=Q.cap.upper(np.full(len(u[0]),1.68),u[0],1.68)
                    scale=np.array([1.,1.68,1.,1.68**2,1.68,1.])[:,None,None]
                    hard=[abs(W[:,a0]-a1*scale).max(axis=(1,2)).tolist() for a0,a1 in ((0,left),(-1,right))]
                    den=np.sqrt(np.linalg.det(f['G'])).reshape(x.shape);ar=prior.area(W,x)/(2*np.pi*np.trapezoid(den.mean(axis=1),x[:,0]))
                    row['layouts'].append(dict(geometry=m,metric=metric,area_ratio=ar,chart=chart,global_extra_label_margin=margin,
                        hard_six=hard,field=save(f'new-sharp-center-world-{ti}-{j}.npz',x=x,u=u,W=W,G=G)));write()
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['issue']=repr(e);write();break
        doc.update(status='complete',scope='Fresh spatial and material changes of one continuous family. Physical fields share the actual, unchanged initial metric; all numerical extrema are evaluated on the indicated layouts.');write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
