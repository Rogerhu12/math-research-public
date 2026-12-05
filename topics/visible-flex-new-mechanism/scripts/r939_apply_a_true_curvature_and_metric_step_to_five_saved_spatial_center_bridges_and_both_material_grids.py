"""Read every saved actual position and change five physical bridges and their material charts jointly."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r939_measure_five_raised_receivers_with_true_center_port_spectra_and_both_physical_envelopes_on_their_actual_induced_initial_metric as source
import r939_move_five_actual_rolling_center_surfaces_and_their_material_coordinates_against_the_same_initial_metric_and_both_signed_focal_radii as fit
p,w,base=source.p,source.w,source.base
r=.2997
L=1.68

def read(folder,ref):
    f=folder/ref['name'];b=f.read_bytes()
    if len(b)!=ref['bytes'] or hashlib.sha256(b).hexdigest()!=ref['sha256']:raise ValueError('Saved numerical field identity changed')
    with np.load(f,allow_pickle=False) as z:return dict(z)

def sample(H,z,t):
    J=np.broadcast_to(np.eye(2),(len(z),2,2))
    X,N,G,K,T,Y,c=base.geom(H,z,t,r,J)
    ids=np.unravel_index(np.argmax(abs(K)),K.shape)
    return dict(peak=float(abs(K[ids])),site=[float(z[ids[0]]),float(t[ids[0]])],rho=float(H[5].min()),
        max_qz=float((H[2]/np.hypot(1.,H[1])**3).max()),min_outer_height_rate=float(np.min(1-r*H[2]/np.hypot(1.,H[1])**3)),
        center_section_R=float(np.linalg.norm(Y,axis=1).max()),outer_section_R=float(np.linalg.norm(X,axis=1).max()))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());pin=cfg['moving_return'];ref=cfg['moving_center_spectra']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='recovering five saved true center surfaces',source_run=pin['run'],candidates=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**values):
        f=a.out/name;np.savez_compressed(f,**values)
        raw=f.read_bytes();return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        native=read(a.input/'native',cfg['native']['samples']);folder=a.input/'moving_return'
        wide=p.ExtendedWide(native,cfg['shifted']['ring']);left=p.ports.Donor(wide,False,r);s=[]
        for i,t in enumerate(cfg['velocity_motion']['times']):
            net=read(folder,pin['net'+str(i)]);direct=read(folder,pin['center'+str(i)])
            fields=[read(folder,pin['world'+str(i)+str(j)]) for j in range(2)]
            b=w.Body(wide,t,L);b.H=float(net['real_pole']);d=w.previous.donor
            b.cap.cp=d.source.Cap([b.S,b.H,b.q,b.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],d.Identity(),0.,0.,0.);b.sp=w.Spindle(b.S,b.h,b.H,b.q)
            B=fit.restore(net);C=net['C'];br=source.recover.Bridge(B,C.copy(),left,p.SpindleCenter(b.sp,r),b,r,ref['widths'])
            hx,hn=base.earlier.cloud(wide,b,native);cz=hx[:,2]-r*hn[:,2];hard=(cz<=B.z0)|(cz>=B.z1)
            z,t0=direct['z'].ravel(),direct['theta'].ravel()
            f=fields[0];m=w.previous.parent.smooth(t)
            s.append(dict(bridge=br,old=C,body=b,hard=(hx[hard],hn[hard]),budget=1.4985+.29*m,slab=.740+.28*m,fields=fields,
                Q=fit.control_family(B),G=f['G'].reshape(-1,2,2),W=f['W'],x=f['x'],u=f['u'],
                z=z,t=t0,H=direct['h'].reshape(6,-1),original_k=direct['k'].reshape(-1,2)))
        step,lp=fit.direction(s,r);doc['coupled_direction']=lp
        layout0=[]
        for j in range(2):layout0.append(max(max(abs(np.log(base.earlier.relative(s[0]['fields'][j]['G'],st['fields'][j]['W'])))) for st in s))
        doc['initial_layout_logs']=layout0
        for i,st in enumerate(s):
            Q=st['Q'];k=Q.shape[-1];st['dC']=Q@step[i,:k];st['label']=step[i,k:]
            B=st['bridge'].B;z,t=st['z'],st['t']
            D=fit.traces(B,Q,st['bridge'].widths,z,t);st['dH']=np.stack([v@step[i,:k] for v in D])
            # A distinct angular/radial layout includes both transition collars.
            g=np.array([.011,.047,.106,.219,.39,.51,.619,.757,.898,.971,.989])
            zi=np.unique(np.r_[B.z0+B.span*(np.arange(57)+.37)/57,B.z0+ref['widths'][0]*g,B.z1-ref['widths'][1]*g])
            zz,tt=np.meshgrid(zi,np.r_[0.,(np.arange(71)+.43)*np.pi/(2*71),np.pi/2],indexing='ij')
            zz,tt=zz.ravel(),tt.ravel();st['z2']=zz;st['t2']=tt;st['H2']=st['bridge'].center(zz,tt)
            D=fit.traces(B,Q,ref['widths'],zz,tt);st['dH2']=np.stack([v@step[i,:k] for v in D])
        doc['independent_baseline']=[sample(st['H2'],st['z2'],st['t2']) for st in s]
        doc['increments']=save('joint-center-and-material-increments.npz',step=step,physical=np.stack([st['dC'] for st in s]),labels=np.stack([st['label'] for st in s]));write()
        # The exact center field is affine in the stored physical changes, including its two true grafts.
        screens=[]
        for amp in (.12,.27,.49,.73,1.):
            pair=[[sample(st['H']+amp*st['dH'],st['z'],st['t']),sample(st['H2']+amp*st['dH2'],st['z2'],st['t2'])] for st in s]
            screens.append(dict(amplitude=amp,geometry=pair,max_peak=max(e['peak'] for pp in pair for e in pp),
                minimum_rho=min(e['rho'] for pp in pair for e in pp),height_rate=min(e['min_outer_height_rate'] for pp in pair for e in pp)))
        doc['screens']=screens;write()
        legal=[p0 for p0 in screens if p0['minimum_rho']>0 and p0['height_rate']>1e-4]
        if not legal:raise ArithmeticError('Every proposed step lost a sampled positive radius or outer height chart')
        chosen=[min(legal,key=lambda z:z['max_peak'])]
        other=[v for v in legal if v is not chosen[0]]
        if other:chosen.append(max(other,key=lambda z:z['amplitude']) if chosen[0]['amplitude']<.73 else min(other,key=lambda z:abs(z['amplitude']-.49)))
        for item in chosen:
            amp=item['amplitude'];row=dict(amplitude=amp,worlds=[]);doc['candidates'].append(row);write()
            reference={};relmax=[0.,0.]
            try:
                for i,st in enumerate(s):
                    br=st['bridge'];br.C=st['old']+amp*st['dC'];mat=amp*st['label'];body=st['body']
                    rec=dict(time=float(cfg['velocity_motion']['times'][i]),layouts=[]);row['worlds'].append(rec)
                    rec['controls']=save(f'candidate-{amp}-center-{i}.npz',C=br.C,labels=mat,knots=br.B.t,cut=[br.B.z0,br.B.z1],hard_rows=br.B.coeff,real_pole=body.H)
                    for j,f in enumerate(st['fields']):
                        x,u=f['x'],f['u'];A,margin=fit.labels.material(x,u,mat)
                        W,info=br.field(A[0,0].reshape(x.shape),A[1,0].reshape(x.shape));W=fit.labels.pull(W,A)
                        G=base.earlier.gram(W)
                        if i==0:reference[j]=G.copy()
                        rr=base.earlier.relative(reference[j],W);relmax[j]=max(relmax[j],float(max(abs(np.log(rr)))))
                        measure=base.earlier.old.earlier.energy.metrics(W,st['hard'],r)
                        scale=np.array([1,L,1,L*L,L,1])[:,None,None]
                        lower=wide.raw(np.full(u.shape[1],wide.ta),u[0]+body.beta);upper=body.cap.upper(np.full(u.shape[1],L),u[0],L)
                        hard6=[np.max(abs(W[:,h]-raw*scale),axis=(1,2)).tolist() for h,raw in ((0,lower),(-1,upper))]
                        rec['layouts'].append(dict(relative=rr,radius_and_balls=measure,global_label_derivative_margin=margin,
                            hard_six=hard6,chart=info,field=save(f'candidate-{amp}-world-{i}-{j}.npz',W=W,G=G,x=x,u=u)));write()
                row['max_log']=relmax
                initial_peak=max(max(lp['initial_true_focal']),max(v['peak'] for v in doc['independent_baseline']))
                penetration=max(ball['penetration'] for rec in row['worlds'] for l in rec['layouts'] for ball in l['radius_and_balls']['balls'])
                D=max(l['radius_and_balls']['diameter'] for l in row['worlds'][0]['layouts'])
                row['passes_finite_joint_descent']=bool(all(u<v-1e-6 for u,v in zip(relmax,layout0)) and item['max_peak']<initial_peak-1e-5 and D<=10*r and penetration<2e-7)
                row['status']='complete';write()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                row['status']='incomplete';row['issue']=repr(e);write()
        doc['status']='complete with per-candidate status';doc['scope']='Each complete finite candidate defines all physical nets and compact material charts at five times. Its own initial induced metric is compared on two actual layouts. The independent curvature checks include physical splice layers, and the rolling-ball reads are finite.';write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
