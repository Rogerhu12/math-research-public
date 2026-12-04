"""Test full new hard poses and clocks before transporting a verified complete wide field and its two material collars."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
from scipy.interpolate import BPoly
import r938_fit_the_full_earlier_wide_world_after_matching_its_donors_on_common_spatial_rays_and_releasing_its_horizontal_centers as root
import r938_place_the_entire_earlier_wide_cap_using_both_rim_normals_material_phase_and_actual_meridian_path_capacity as transfer
old=root.previous
ref=old.ref
port=root.port
prev=root.prev
repair=root.repair

def direct(W,ang,translation):
    c,s=np.cos(ang),np.sin(ang);R=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
    F=W@R.T;F[0]+=translation;return F

def material_coords(s,u,L0,L,beta):
    s,u=np.broadcast_arrays(s,u);a=.065;b=L0-.065;dl=L-L0
    if 1+min(dl,0.)*1.875/(b-a)<=.1:raise ArithmeticError('The connecting material clock loses its monotone inverse')
    lo=np.zeros_like(s);hi=np.full_like(s,L0)
    for _ in range(54):
        t=(lo+hi)/2;v=transfer.weights(t,a,b,0)[0];res=t+dl*v-s
        lo=np.where(res<0,t,lo);hi=np.where(res>=0,t,hi)
    t=(lo+hi)/2;t=np.where(s==0,0,t);t=np.where(s==L,L0,t)
    g,g1,g2=transfer.weights(t,a,b,0);v=u+beta*g;d=1/(1+dl*g1);dd=-dl*g2*d**3
    return t,v,beta*g1,beta*g2,d,dd

def pull(W,p,q,d,dd):
    X,T,U,A,M,C=W
    ex=lambda v:v[...,None]
    V=T+ex(p)*U
    return np.stack((X,ex(d)*V,U,ex(d*d)*(A+2*ex(p)*M+ex(p*p)*C+ex(q)*U)+ex(dd)*V,ex(d)*(M+ex(p)*C),C))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['pose'];out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='testing true rigid cap placements',previous_affine_steps=0,previous_pose_programs=0,bodies=[])
    def read(slot,k):
        pp=cfg[slot][k];f=args.input/slot/pp['name'];v=f.read_bytes()
        if len(v)!=pp['bytes'] or hashlib.sha256(v).hexdigest()!=pp['sha256']:raise ValueError('Archived input changed')
        if f.suffix=='.json':return json.loads(v)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def archive(name,**fields):
        f=out/name;np.savez_compressed(f,**fields);v=f.read_bytes();return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    save()
    try:
        ctx.prec=144;n=read('native','samples');definition=read('native','definition');last=read('affine_return','summary')
        if last['status']!='complete':raise ValueError('The complete affine parents are absent')
        ring=cfg['shifted']['ring'];t0=n['t'][ring];native=port.whole_native(n,*cfg['shifted']['native_interval']);N=o['hard_labels'];M=o['full_phase_cells']
        if M%N:raise ValueError('The angular phase does not register the fine hard circles')
        theta=2*np.pi*np.arange(N)/N;hardL=native(np.full_like(theta,t0),theta);n0=root.diam.fit.W.geometry(hardL)[0]
        lower=ref.phase.lower_boxes(n,[1,.0,.3,.8,0,1],ring,1/512,M)
        mesh=n['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3);ln,_,_,lk,_=root.diam.fit.W.geometry(shoulder)
        belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for i,parent in enumerate(last['bodies']):
            pre=str(i)+'_';row=dict(short_metrics=[],hard_candidates=[],measure=[],thin=[]);doc['bodies'].append(row);save()
            try:
                saved=read('world_return',pre+'selected');wpar=read('affine_return',pre+'parameters')
                cap=saved['cap'].tolist();S,H,cut,h,axis,_=cap;L0=float(saved['L']);shift=saved['shift'];model=repair.unpack(saved)
                row.update(cap=cap,parent_L=L0,parent_fixed_clock_obstruction=prev.previous_chain(cap,L0,parent['material'][1]['chain']['points']))
                z0=model.lo.z;z1=model.hi.z;held=read('affine_return',pre+'world')
                y=held['y'];uu=held['u'];small=held['W'][0,:,::4];levels=np.round(np.linspace(0,len(y)-1,12)).astype(int)
                cap0=port.cap_source(cap)
                def donor(s,u):
                    W=cap0(s,u);W[0]+=shift;return W
                hardR=donor(np.ones_like(theta),theta);n1=root.diam.fit.W.geometry(hardR)[0]
                clocks=[];allstate=[]
                for L in o['lengths']:
                    tr=dict(L=L);row['short_metrics'].append(tr)
                    try:
                        prof,st,des=ref.design(definition['controls'],t0,cap,L)
                        tab=ref.phase.cells(prof,st,5,Q(1,5));ok,margin,_=ref.phase.certificate(tab,Q(0),Q(1042,100));tr['gauss']=ok
                        if not ok:continue
                        cells=transfer.gate.radial_boxes(prof,st,3)
                        bounds=[float(transfer.gate.path_upper(cells,k,N).upper()) for k in range(N//2+1)]
                        U=np.array([bounds[min(j,N-j)] for j in range(N)])*np.sqrt(1.000001)
                        clocks.append((L,U));allstate.append((prof,st,tab));tr['radial_path_upper']=bounds
                    except (ArithmeticError,ValueError) as e:tr['issue']=repr(e)
                    finally:save()
                if not clocks:raise ArithmeticError('No newly designed reference passed the global curvature budget')
                opts=dict(o,seed=o['seed']+i);leaders,count=transfer.propose(small,hardL[0],n0,hardR[0],n1,clocks,o['box'],cap,levels,z0,z1,opts)
                row.update(proposed=count,selection=leaders);save();admitted=[]
                orig=transfer.gate.upper_rim(cap,1.,M)
                for j,trial in enumerate(leaders):
                    c=np.array(trial['c']);b=trial['phase_index'];dh=c[3];C=np.cos(c[0]);T=np.sin(c[0])
                    pose=[c[0],c[1]+C*shift[0]-T*shift[1],c[2]+T*shift[0]+C*shift[1],dh]
                    top=cap.copy();top[1]+=dh;rep=dict(index=j,world_pose=c.tolist(),phase=[b,N],clocks=[]);row['hard_candidates'].append(rep)
                    raw,den,env=transfer.registered_envelope(lower,orig,cap,pose,b*(M//N),1.,M)
                    rep['envelope']=archive(f'earlier-wide-proper-pose-hard-envelope-{i}-{j}.npz',raw=raw,scale=den,pose=pose,phase=[b,N],cap=cap)
                    for k in range(trial['clock'],len(clocks)):
                        L=clocks[k][0];prof,st,tab=allstate[k]
                        mm=ref.mean.transport(prof,st,top,Q(1,5),Q(0),5,5)
                        ok,gap,ix=ref.lower_by_phase(tab,prof.bounds[1][1][0],M,raw,den,o['calibration_slopes'])
                        rep['clocks'].append(dict(L=L,full_phase=ok,gap=gap,offset=ix,signed_mean_excludes=mm['strict']))
                        if ok and not mm['strict']:
                            score=2.8*max(0.,L-trial['longest_allowed_by_path'])+3.0*max(0.,trial['upper_radius']-1.54)+.035*abs(c[0])
                            admitted.append((score,j,k,c,b,mm));rep['approved']=L;break
                    save()
                if not admitted:raise ArithmeticError('The tested poses missed all new complete phase and mean budgets')
                _,winner,k,c,b,mm=min(admitted,key=lambda v:v[0]);L=clocks[k][0];prof,st,tab=allstate[k];beta=2*np.pi*b/N
                if beta>np.pi:beta-=2*np.pi
                law=BPoly(np.array([v@st[1] for v in prof.B]).T,prof.x);row.update(winner=winner,L=L,beta=beta,pose=c.tolist(),mean=mm,
                    new_state=archive(f'wide-posed-and-reregistered-clock-{i}.npz',L=L,metric=st,knots=prof.x,oldL=L0,c=c,beta=beta,cap=cap,shift=shift));save()
                oldaff=root.deform.Deformation(*wpar['z_lim'],wpar['knots'][6:-6]);width=float(wpar['width'])
                rg=lambda a,b,z:type('Range',(),dict(lo=float(a),hi=float(b),z=float(z)))()
                bm=old.label.Material(model,None,rg(native.arc[0],native.arc[-1],z0),rg(1-S*.73,1+S*.21,z1),native,donor,t0,L0,cfg['center_field']['material_angles'],cfg['center_field']['width'])
                ports=((native,t0,(native.arc[0],native.arc[-1])),(donor,1-L0,(1-S*.73,1+S*.21)))
                co,si=np.cos(c[0]),np.sin(c[0]);Rot=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
                tt,us=np.meshgrid(np.linspace(0,cut,33),np.arange(109)*2*np.pi/109,indexing='ij');xc,nc=prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,us)
                fixed=(np.vstack((shoulder[0],belt,(xc.reshape(-1,3)+shift)@Rot.T+c[1:4])),np.vstack((ln,ln[:len(belt)],nc.reshape(-1,3)@Rot.T)))
                kh=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(cut)**2)/(S*h*np.cos(cut))))
                for j,(nr,na,off) in enumerate(o['held']):
                    y=(1-np.cos(np.linspace(0,np.pi,nr)))/2;us=2*np.pi*(np.arange(na)+off)/na;s=L*y[:,None]
                    ss,uv,p,q,d,dd=material_coords(s,us[None,:],L0,L,beta)
                    base,_=old.field(bm,ss,uv);real=repair.repair(base,model,ports,ss,uv,width,cfg['center_field']['width'])
                    real=root.transform(real,oldaff,wpar['c']);W=pull(transfer.turn_jet(real,z0,z1,c),p,q,d,dd)
                    E,F,G,_,tr,_=prev.rings.geom.measurements(W);seam=[]
                    for jj,QH in ((0,native(np.full_like(us,t0),us)),(-1,direct(donor(np.ones_like(us),us+beta),c[0],c[1:4]))):
                        seam.append(abs(W[:,jj]-QH).max(axis=(1,2)).tolist())
                    row['measure'].append(dict(actual=root.actual(W,fixed,kh),relative=float(prev.rings.geom.spectral(E,F,G,law(y)).max()),
                        phase=prev.s.phase_threshold(W,y,us,law(y),L),path=prev.rings.geom.chains(W[0],(H+c[3])/5),seam=seam,
                        archive=archive(f'whole-wide-selected-pose-{i}-{j}.npz',W=W,y=y,u=us)));save()
                for j in (0,1):
                    d=read('affine_return',pre+'probe'+str(j));W=transfer.turn_jet(d['W'],z0,z1,c)
                    row['thin'].append(dict(side=j,physical_peak=root.peak(W),archive=archive(f'selected-wide-posed-collar-{i}-{j}.npz',W=W,s_old=d['s'],u_old=d['u'])));save()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row.update(issue=repr(e),trace=traceback.format_exc());save()
        doc.update(status='complete',scope='Each stored pose moves the actual upper disk and the interior positions and changes the material phase. The complete hard two-rim angular comparison and signed mean transport are recomputed for every accepted reference. A fixed old world is not relabeled as a new physical realization.');save()
    except BaseException as e:doc.update(status='partial',issue=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
