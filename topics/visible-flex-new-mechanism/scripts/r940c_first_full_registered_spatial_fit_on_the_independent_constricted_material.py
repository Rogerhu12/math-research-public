"""First frozen-C spatial continuation from the exact C reference and a distinct real B migration."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import assess,real_principal
from r940b_actual_peak_repair_and_joint_positive_latitude_cartesian_step import recover
from r940b_compact_ambient_strains_and_full_support_diameter import Ambient,Changed
from r940b_positive_latitude_graphs_and_real_normal_flux_transport import Space,Graph
from r940b_curvature_replacement_on_the_measured_full_ring_and_its_neighborhood import RingRepair,pocket137
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import ID,Source,Registered,rule,target
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured

material_rule=measured('C_complete_fixed_metric_on_new_material_rule')(rule)

LIMIT=np.array([1.45,2.,.7,.7,.22,.36,.36,.29,.29,.38,.38,.31,.31,.38,.38,.22,.22])
SCALE=np.array([.30,.44,.20,.20,.10,.17,.17,.13,.13,.20,.20,.18,.18,.12,.12,.08,.08])


def restore_b(src):
    path=next(src.rglob('r940b-joint-physical-and-two-coordinate-state.npz'),None)
    if path is None:path=next(src.rglob('r940b-material-and-polar-Cartesian-candidate.npz'))
    parent=json.loads(path.with_name('summary.json').read_text())
    if not parent['complete']:raise ValueError('physical donor was not completed')
    w,pkg=recover(path)
    if 'repair_ab' in pkg:
        a,b=pkg['repair_ab'];rep=RingRepair(w,a,b,float(pkg['repair_angle']),int(pkg['repair_power']),pkg['repair_Fourier'])
        w=Applied(w,[rep],[float(pkg['repair_gain'])])
    for j in range(3):
        j=str(j)
        if 'ambient_coeff_'+j not in pkg:break
        c=pkg['ambient_coeff_'+j]
        am=Ambient(c,pkg['ambient_centers_'+j],pkg['ambient_radii_'+j],pkg['ambient_linear_'+j],pkg['ambient_offset_'+j])
        w=Graph(Changed(w,am,c),Space(),pkg['positive_graph_'+j])
    return w,parent


def quality(rows,g):
    eta=max(v['eta'] for v in rows)
    d=[max(0.,g['curvature_ratio']-1), max(0.,g['ball_defect'])**.5,
       max(0.,.3-g['held_fraction'])*5,max(0.,-g['partner_margin'])/g['D0'],max(0.,.2-g['grip']/g['D0'])]
    return dict(eta=eta,geometry_deficits=d,geometry_norm=float(np.linalg.norm(d)),
                macro_gap=g['held']-.3*g['D0'],geometry_passed=g['finite_pass'])


def sample_model(w,groups):
    selected=[]
    for blocks in groups:
        for k,t,p,g in blocks:
            y=w.six(k,t,p);V=y[:,1:3]/np.sqrt(g)[:,:,None];h=V@V.swapaxes(1,2)
            lam,U=np.linalg.eigh(h);_,K=real_principal(y)
            idx=np.unique(np.r_[np.argsort(np.max(abs(lam-1),axis=1))[-20:],
                np.argsort(np.max(abs(K),axis=1))[-12:],np.linspace(0,len(t)-1,min(16,len(t)),dtype=int)])
            selected.append((k,t[idx],p[idx],g[idx],U[idx]))
    return selected


@measured('C_all_seventeen_signed_finite_columns_under_fixed_target_and_full_support_direction')
def model(source,q,groups,geom):
    spec=sample_model(Registered(source,q),groups);e=np.asarray(geom['held_axis']);flip=np.array([-1.,-1.,1.])
    def features(q):
        rows=[];curv=[];xs=[];w=Registered(source,q)
        for k,t,p,g,U in spec:
            Y=w.six(k,t,p);A=Y[:,1:3]/np.sqrt(g)[:,:,None]
            h=A@A.swapaxes(1,2);rows.extend(np.diagonal(U.swapaxes(1,2)@h@U,axis1=1,axis2=2).ravel()-1)
            _,K=real_principal(Y);curv.extend(K.ravel());xs.extend(Y[:,0])
        return np.asarray(rows),np.asarray(curv),np.stack(xs)
    f,k,X=features(q);n=len(X)
    # The fixed disk's support is included in both phases.
    from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import upper_static
    p=np.linspace(0,2*np.pi,61,endpoint=False);cap,_=upper_static(1.13*np.cos(p),1.13*np.sin(p))
    x0=np.vstack((X,cap));xpi=np.vstack((X*flip,cap))
    src=int(np.argmax(x0@e));dst=int(np.argmax(xpi@e))
    hull=ConvexHull(x0).vertices;dd=squareform(pdist(x0[hull]));ii,jj=np.unravel_index(np.argmax(dd),dd.shape)
    i,j=hull[ii],hull[jj];direction=(x0[i]-x0[j])/dd[ii,jj]
    def pair(xx):
        x=np.vstack((xx,cap));pi=np.vstack((xx*flip,cap))
        return (x[i]-x[j])@direction,(x[src]-pi[dst])@e
    def cofactor(qq):
        r,v,xx=features(qq);d,h=pair(xx);return np.r_[r,v,d,h]
    col=[];unit=np.eye(len(q));hstep=6e-5
    for u in unit:col.append((cofactor(q+hstep*u)-cofactor(q-hstep*u))/(2*hstep))
    J=np.stack(col,axis=1);test=np.sin(.318+np.arange(len(q)));test/=np.linalg.norm(test)
    fd=[]
    for h in (2.4e-4,1.2e-4,6e-5):
        val=(cofactor(q+h*test)-cofactor(q-h*test))/(2*h)
        # The curvature derivative at a repeated principal value is not unique.
        # Record this separately; the metric rows use the same fixed directions.
        fd.append(dict(h=h,metric=float(np.max(abs(val[:len(f)]-J[:len(f)]@test))),
            curvature=float(np.max(abs(val[len(f):-2]-J[len(f):-2]@test))),support=float(np.max(abs(val[-2:]-J[-2:]@test)))))
    if min(z['metric'] for z in fd)>6e-5: return [],dict(FD=fd,metric_derivative_passed=False)
    Jf=J[:len(f)];Jk=J[len(f):-2];JD,JH=J[-2:]
    ans=[];D=geom['D0'];H=geom['held'];tau=.1*D;K=tau*k
    Kp=tau*Jk+.1*k[:,None]*JD
    for penalty,trust in ((.45,.55),(1.5,1.),(6.,1.)):
        # Final column is a visible geometry slack; actual shape and all phase
        # partner pairs are separately evaluated before a physical acceptance.
        A=np.vstack((np.c_[Jf,-np.ones(len(f)),np.zeros(len(f))],np.c_[-Jf,-np.ones(len(f)),np.zeros(len(f))],
            np.c_[Kp,np.zeros(len(k)),-np.ones(len(k))],np.c_[-Kp,np.zeros(len(k)),-np.ones(len(k))],
            np.r_[.3*JD-JH,0.,-1.][None,:],np.r_[.2*JD,0.,-1.][None,:]))
        rhs=np.r_[-f,f,1.-K,1.+K,H-.3*D,2.26-.2*D]
        bounds=list(zip(np.maximum(-trust*SCALE,-LIMIT-q),np.minimum(trust*SCALE,LIMIT-q),strict=True))
        z=linprog(np.r_[np.zeros(len(q)),1.,penalty],A_ub=A,b_ub=rhs,bounds=bounds+[(0,None),(0,None)],method='highs')
        if z.success:ans.append((z.x[:-2],dict(penalty=penalty,trust=trust,predicted_metric=z.x[-2],predicted_geometry=z.x[-1])))
    return ans,dict(FD=fd,metric_derivative_passed=True,singular_values=np.linalg.svd(J,compute_uv=False),observed_rows=len(f))


def seeds():
    for a,d,b in ((.58,.80,.08),(.75,.45,0.),(.83,.55,.09),(.88,.85,-.07),(.96,.45,.12),
                  (1.,.75,0.),(1.,1.05,.12),(1.08,.15,-.09),(1.12,.52,.07),(1.18,.75,.12),
                  (.65,1.35,-.10),(.82,1.15,.10)):
        q=np.zeros(17);q[0]=a;q[1]=d;q[4]=b;yield q


def main(src,out,run,artifact):
    out.mkdir(parents=True,exist_ok=True);donor,parent=restore_b(src);source=Source(donor)
    st=dict(material=ID,donor_run=run,donor_artifact=artifact,complete=False,seeds=[],rounds=[],accepted=[],
            continuous_metric_verified=False,continuous_reach_verified=False)
    q=np.zeros(17)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        p=out/'partial';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        p.replace(out/'summary.json');np.savez_compressed(out/'r940c-frozen-material-physical-and-angular-state.npz',q=q,material=ID)
    try:
        groups=[material_rule(n,k,phase) for n,k,phase in ((23,33,.21),(32,51,.43),(41,73,.67))]
        t,p=pocket137();groups.append([('tube',t,p,target('tube',t,p))])
        rr=assess(Registered(source,q),groups);gg=observe(Registered(source,q),rr)
        st['exact_axisymmetric_reference']=dict(rows=rr,geometry=gg,shape_controls=q.copy())
        candidates=[]
        for qq in seeds():
            w=Registered(source,qq);rows=assess(w,groups[:1]);g=observe(w,rows,27);z=quality(rows,g)
            rec=dict(q=qq,coarse=z,D=g['D0'],held=g['held'],ratio=g['curvature_ratio'],ordered_ball_defect=g['ball_defect'])
            candidates.append((not g['finite_pass'],z['geometry_norm']+.15*z['eta'],qq,rec));st['seeds'].append(rec)
        finalists=[]
        for _,_,qq,rec in sorted(candidates,key=lambda a:a[:2])[:5]:
            w=Registered(source,qq);rows=assess(w,groups);g=observe(w,rows);z=quality(rows,g)
            rec['full']=dict(rows=rows,geometry=g);finalists.append((not g['finite_pass'],z['geometry_norm']+.15*z['eta'],qq,rows,g,z))
        _,_,q,rows,g,z=min(finalists,key=lambda a:a[:2]);q=q.copy()
        st['selected_moving_start']=dict(q=q.copy(),rows=rows,geometry=g,quality=z);save()
        for it in range(4):
            opts,diag=model(source,q,groups,g);rec=dict(model=diag,trials=[]);st['rounds'].append(rec);save()
            choices=[]
            for d,desc in opts:
                for step in (1.,.5,.22,.09):
                    tr=q+step*d
                    try:
                        world=Registered(source,tr);read=assess(world,groups)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        rec['trials'].append(dict(model=desc,step=step,rejected=str(exc)));continue
                    rough=max(x['eta'] for x in read)+1.6*max(0.,g['tau']*max(x['max_principal'] for x in read)-1.)
                    choices.append((rough,tr,read,desc,step))
            good=[]
            for _,tr,read,desc,step in sorted(choices,key=lambda x:x[0])[:7]:
                world=Registered(source,tr);gg=observe(world,read);zz=quality(read,gg)
                rec['trials'].append(dict(q=tr,step=step,model=desc,quality=zz,D=gg['D0'],held=gg['held'],ratio=gg['curvature_ratio']))
                if g['finite_pass']:ok=gg['finite_pass'] and zz['eta']<z['eta']-2e-5
                else:ok=(gg['finite_pass'] or zz['geometry_norm']+.15*zz['eta']<z['geometry_norm']+.15*z['eta']-.0001)
                if ok:good.append((not gg['finite_pass'],zz['geometry_norm']+.15*zz['eta'],tr,read,gg,zz))
            if not good:break
            _,_,new,rows,g,z=min(good,key=lambda x:x[:2])
            st['accepted'].append(dict(q=new.copy(),spatial=bool(np.any(q[:13]!=new[:13])),
                material_map=bool(np.any(q[13:]!=new[13:])),actual=z));q=new.copy();save()
        independent=material_rule(49,101,.38);hold=assess(Registered(source,q),[independent]);gval=observe(Registered(source,q),rows+hold,61)
        st.update(complete=True,final=rows,held_out=hold[0],held_out_geometry=gval,final_q=q)
    except Exception as exc:
        st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save()
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),material=ID,accepted=st['accepted'],
            reference=st.get('exact_axisymmetric_reference'),initial=st.get('selected_moving_start'),final=st.get('final'),
            held_out=st.get('held_out'),held_out_geometry=st.get('held_out_geometry'),exclusive_scientific_ns=st['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--run',type=int,required=True);p.add_argument('--artifact',type=int,required=True)
    a=p.parse_args();main(a.source,a.out,a.run,a.artifact)
