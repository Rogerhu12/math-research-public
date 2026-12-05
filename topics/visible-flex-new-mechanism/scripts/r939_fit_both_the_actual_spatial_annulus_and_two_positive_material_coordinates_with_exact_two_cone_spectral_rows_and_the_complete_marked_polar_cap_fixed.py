"""Actual nonlinear trial of joint physical and two-coordinate conic steps on the complete marked spindle."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy import sparse
import r939_evaluate_the_entire_polar_pose_family_in_the_saved_positive_material_charts_at_arbitrary_time_and_position as original
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat
import r939_fit_the_complete_moving_cap_pose_and_its_annular_continuation_on_the_actual_registered_spindle_and_its_fixed_initial_metric as base
import r939_form_the_full_two_by_two_material_spectrum_cones_for_a_cap_fixing_spatial_displacement_and_a_positive_angular_and_radial_map as joint
from r939_move_material_points_inside_the_polar_shell_by_a_spatial_displacement_that_vanishes_exactly_on_the_complete_spindle_cap import profile,Model


def physical(F,steps,cap,op):
    for regions,c in steps:F=Model(F,regions,cap,op).read(c)
    return F


def hard_frame(X,N):
    axes=np.eye(3)[np.argmin(abs(N),axis=1)];u=np.cross(N,axes);u/=np.linalg.norm(u,axis=1)[:,None]
    T=np.stack((u,np.cross(u,N)),axis=1)
    return dict(X=X,N=N,T=T,II=np.zeros((len(X),2,2)))


def contacts(F,hard,size,seed):
    return np.asarray(base.earlier.previous.horizontal.sampled_contacts(SimpleNamespace(r=.357),F,(hard['X'],hard['N']),size,seed))


def mass_field(folder,lev,M):
    raw=base.area_mesh(folder,16,lev)
    c,p=M.parameters(1.);F=base.psi({k:raw[k] for k in ('X','T','acc')},c,p)
    g=base.read(folder/f'posed-boundary-energy-4-{lev}.npz')
    if np.max(abs(F['G']-g['G']))>4e-11:raise ArithmeticError('Retained energy chart mismatch')
    return raw,F,g


def material_trial(M,d,layers,steps,cap,op):
    x,u=d['x'],d['u'];key={}
    class Source:
        def eval(self,q,a):
            W=d['W'].copy();moving=np.flatnonzero((q!=x)|(a!=u))
            for idx in np.array_split(moving,max(1,(len(moving)+799)//800)):
                if len(idx):W[:,idx]=base.jets(M.eval(1.,q[idx],a[idx],True))
            return mat.unpack(W)
    old=mat.compose(Source(),layers,x,u)
    F=base.spatial.frame(dict(X=old['X'],T=old['T'],acc=old['acc']))
    return physical(F,steps,cap,op),old


def metrics(d,Y):
    v=mat.metric(d['reference_G'],Y['G'])
    v.update(curvature=float(np.max(abs(Y['K']))));return v


def final_energy(folder,lev,F,raw,prior):
    tri=raw['triangle'];nq=len(F['X'])//len(tri)
    m=base.earlier.previous.energy.Mesh.__new__(base.earlier.previous.energy.Mesh)
    m.tri=tri;m.area=raw['area'];m.grad=raw['gradient'];m.na=len(raw['hard_trace'])//2
    m.n=len(raw['radial_grid'])*m.na;m.rows=np.repeat(tri,3,axis=1).ravel();m.cols=np.tile(tri,(1,3)).ravel()
    with np.load(folder/f'bounded-reference-{lev}-mesh-0.npz') as z:m.U0,m.L0=z['upper'],z['lower']
    det=np.sqrt(np.linalg.det(F['G']));A=det[:,None,None]*np.linalg.inv(F['G'])
    if prior is None:
        U,L,p,s,f,*_=m.solve(A.reshape(-1,nq,2,2).mean(axis=1),raw['hard_trace'])
    else:U,L,p,s,f=[prior[k] for k in ('upper','lower','primal','stream','flux')]
    return dict(area=float(raw['weights']@det/raw['area0']),ratios=[float(k[0]) for k in m.spectral(U,L)]),dict(G=F['G'],X=F['X'],T=F['T'],N=F['N'],II=F['II'],upper=U,lower=L,primal=p,stream=s,flux=f)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);op=cfg['cap_implicit_joint']
    t0=time.perf_counter();M=original.Movie(cfg,folder);C,pose=M.parameters(1.);cap=profile(M.parent,1.,C,pose)
    layouts=[base.read(folder/f'posed-original-material-4-{i}.npz') for i in (-1,0,1,2)]
    x,u=layouts[0]['x'],layouts[0]['u'];raw,EF,EG=mass_field(folder,'coarse',M)
    hard=hard_frame(*M.hard(1.));rows=[];fields=[];layers=[];data=layouts[0];F=base.from_w(data['W']);read_world=F
    orient=float(np.sign(np.einsum('ij,ij->i',F['N'],data['outward_normal']).mean()))
    def oriented(f):return dict(f,N=orient*f['N'])
    def report(kind,**kw):
        rr=dict(kind=kind,seconds=time.perf_counter()-t0,**kw);rows.append(rr)
        s=json.dumps(dict(rows=rows),allow_nan=False,default=mat.scalar);(out/'summary.tmp').write_text(s);(out/'summary.tmp').replace(out/'summary.json')
        print('REGISTERED_IMPLICIT_CAP_JOINT',kind,json.dumps(rr,default=mat.scalar)[:3900],flush=True)
    live=np.unique(np.r_[np.linspace(0,len(x)-1,13,dtype=int),np.argmax(np.linalg.eigvalsh(F['G'])[:,1])])
    restored=M.eval(1.,x[live],u[live],True);err=np.max(abs(base.jets(restored)-data['W'][:,live]))
    if err>3e-7:raise ArithmeticError(('Material-coordinate reconstruction',err))
    initial_area=raw['weights']@np.sqrt(np.linalg.det(EF['G']))/raw['area0']
    report('start',points=len(x),orientation=orient,material_full_jet_max=err,area=initial_area,initial=metrics(data,F),cap={k:v for k,v in cap.items()})
    for it in range(op['steps']):
        layer=mat.Layer(op['knots'],op['angular'],op['entry_bound'])
        regions,ids=joint.choose(F,data['reference_G'],op);mod=Model(F,regions,cap,op)
        curEF=physical(EF,fields,cap,op);em=Model(curEF,regions,cap,op)
        density=np.sqrt(np.linalg.det(curEF['G']));weights=raw['weights']*density/raw['area0']
        curr_area=float(np.sum(weights));area_row=em.area_gradient(curEF,weights)
        before=metrics(data,F);bf=physical(hard,fields,cap,op)
        ball0=contacts(oriented(read_world),bf,op['ball_work'],1204)
        v,J,check,sol,A,D,H=joint.solve(F,data['reference_G'],x,u,layer,mod,op,[(area_row,curr_area-1.,abs(curr_area-1.)+op['area_slack'])])
        sparse.save_npz(out/f'joint-conic-A-{it}.npz',A)
        np.savez_compressed(out/f'joint-conic-solution-{it}.npz',**sol,H=H,x=x,u=u,base_W=base.jets(F),reference_G=data['reference_G'],regions_index=ids,centers=regions[0],radii=regions[1],axes=regions[2],first=regions[3],second=regions[4],shape=v,material=J)
        report('conic',iteration=it,physical_controls=len(v),material_controls=J.size,kkt=check,model_peak=sol['model_peak'],model_bend=sol['model_bend'],before=before,ball_before=ball0)
        if check['gate']>2e-8:break
        probe=np.unique(np.r_[ids,np.linspace(0,len(x)-1,18,dtype=int),np.flatnonzero((x>.84)&(x<.94))[::103]])
        sample=dict(x=x[probe],u=u[probe],W=data['W'][:,probe],reference_G=data['reference_G'][probe])
        wL=np.linalg.inv(np.linalg.cholesky(sample['reference_G']))
        test=np.sin(.37+np.arange(len(sol['z']))*.821);test[-2:]=0
        fd=[]
        for eps in (-.00004,.00004):
            layer.c[:]=eps*test[mod.size:-2].reshape(2,layer.size).T*layer.box
            y,_=material_trial(M,sample,layers+[layer],fields+[(regions,eps*test[:mod.size]*sol['units'])],cap,op)
            fd.append(wL@y['G']@wL.transpose(0,2,1))
        derivative=(fd[1]-fd[0])/.00008
        errors=[float(np.max(abs(derivative[:,i,j]-(B@test)[probe]))) for B,(i,j) in zip(D,((0,0),(0,1),(1,1)))]
        report('joint_derivative',iteration=it,component_errors=errors,points=len(probe))
        if max(errors)>4e-5:raise ArithmeticError(('Joint metric cotangent failure',errors))
        accepted=False
        for a in op['amplitudes']:
            layer.c[:]=a*J;certificate=layer.certificate()
            steps=fields+[(regions,a*v)]
            world=physical(base.from_w(data['W']),steps,cap,op);b=physical(hard,steps,cap,op)
            after_ball=contacts(oriented(world),b,op['ball_work'],1204)
            geo=float(np.max(abs(world['K'])));base_geo=float(np.max(abs(read_world['K'])))
            area=float(raw['weights']@np.sqrt(np.linalg.det(em.read(a*v)['G']))/raw['area0'])
            if (geo>base_geo+.010 or np.any(after_ball>np.maximum(0.,ball0)+.00020) or abs(area-1)>abs(curr_area-1)+op['area_slack']*1.2):
                report('physical_reject',iteration=it,amplitude=a,curvature=geo,area=area,ball=after_ball);continue
            Yn,coords=material_trial(M,data,layers+[layer],steps,cap,op)
            read=metrics(data,Yn);good=(read['gram']<before['gram']-.00008 and read['curvature']<=max(before['curvature'],base_geo)+.012)
            report('trial',iteration=it,amplitude=a,measure=read,geometry_curvature=geo,area=area,ball=after_ball,accepted=good,physical_displacement=float(np.max(np.linalg.norm(world['X']-read_world['X'],axis=1))),certificate=certificate)
            if good:
                np.savez_compressed(out/f'accepted-joint-material-and-spatial-fields-{it}.npz',coeff=layer.c,controls=a*v,centers=regions[0],radii=regions[1],axes=regions[2],first=regions[3],second=regions[4],knots=op['knots'],angular=op['angular'],entry_bound=op['entry_bound'],time_activation=op['time_activation'],delta=op['delta'],external_width=op['external_width'],soft_radius=op['soft_radius'])
                F,read_world=Yn,world;fields=steps;layers.append(layer);accepted=True;break
        if not accepted:break
    for i,d in enumerate(layouts):
        if i==0 and fields:Y=F
        if fields and i>0:Y,coords=material_trial(M,d,layers,fields,cap,op)
        elif not fields:Y=base.from_w(d['W'])
        q=d['x'].copy();a=d['u'].copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
        for layer in reversed(layers):
            q,a,df,_=layer.jet(q,a);J=J@df
        hard_out=physical(hard,fields,cap,op);baseF=base.from_w(d['W'])
        unregistered=physical(baseF,fields,cap,op)
        ball=contacts(oriented(unregistered),hard_out,op['ball_held'],7403)
        np.savez_compressed(out/f'joint-terminal-source-{i}.npz',x=d['x'],u=d['u'],W=base.jets(Y),reference_G=d['reference_G'],q=q,angle=a,J=J,world_at_old_labels=base.jets(unregistered),normal=orient*Y['N'])
        report('layout',layout=i,points=len(q),before=metrics(d,baseF),after=metrics(d,Y),physical_curvature=float(np.max(abs(unregistered['K']))),ordered=ball)
    for lev in ['coarse','fine']:
        dd,EF,EG=mass_field(folder,lev,M)
        new=physical(EF,fields,cap,op);res,en=final_energy(folder,lev,new,dd,None if fields else EG)
        np.savez_compressed(out/f'joint-terminal-boundary-{lev}.npz',**en)
        report('energy',layout=lev,new_systems=2 if fields else 0,**res)
    manifest=[]
    for p in sorted(out.glob('*.npz')):
        with p.open('rb') as f:manifest.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest()))
    report('complete',accepted=len(fields),files=manifest)
if __name__=='__main__':main()
