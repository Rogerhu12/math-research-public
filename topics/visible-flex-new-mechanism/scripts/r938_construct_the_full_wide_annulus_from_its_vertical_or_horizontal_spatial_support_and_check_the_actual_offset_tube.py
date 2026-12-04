"""Construct the complete new annulus directly from one scalar on the actual selected two-rim support chart."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.spatial import cKDTree
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_use_the_horizontal_support_at_each_world_height_and_differentiate_the_convex_wide_center_envelope_directly as H

def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(norm(a),1e-18)[:,None]
def fmax(a):return float(np.max(a))
def fmin(a):return float(np.min(a))
def linear_material(model,x,u):
    l,r=model.rims
    p0,p1=l.lift(u),r.lift(u);tr=int(np.rint((l.lift(np.zeros(1))[0]-r.lift(np.zeros(1))[0])/S.tau))
    p1=p1+tr*S.tau;d=p1-p0
    a=p0+x*d;v=1+(1-x)*l.angle(u,nu=1)+x*r.angle(u,nu=1)
    w=(1-x)*l.angle(u,nu=2)+x*r.angle(u,nu=2)
    return a,d,v,r.angle(u,nu=1)-l.angle(u,nu=1),w
def pull(model,x,u,c):
    a,d,v,dv,w=linear_material(model,x,u)
    Q,C,(p,t,n,tt,tn,nn)=model.geometry(x,a,c)
    b=d[:,None];f=v[:,None]
    return Q,C,np.array([p,t+b*n,f*n,tt+2*b*tn+b*b*nn,f*(tn+b*nn)+dv[:,None]*n,f*f*nn+w[:,None]*n]),a,v
def compare_ports(model,c,ends,n):
    u=(np.arange(n)+.27)*S.tau/n;out=[]
    for i,hard in enumerate(ends):
        x=np.zeros(n)+i;_,_,six,_,_=pull(model,x,u,c)
        true=S.sample(hard,u);P,T,U,A,M,D=six;Nh=unit(np.cross(true[2],true[1]));N=unit(np.cross(U,T))
        # This is the tangent and acceleration of the coordinate curve required to track the hard material at this rim.
        J=np.stack((T,U),axis=-1);inv=np.linalg.pinv(J,rcond=1e-11);slope=np.einsum('nij,nj->ni',inv,true[1])
        b,g=slope.T;pred=T*b[:,None]+U*g[:,None]
        cur=A*b[:,None]**2+2*M*(b*g)[:,None]+D*g[:,None]**2
        drift=true[3]-cur;acc=np.einsum('nij,nj->ni',inv,drift)
        out.append(dict(raw_same_normalized_chart_six=[fmax(norm(a-b)) for a,b in zip(six,true)],
            max_unaligned_frame_normal=fmax(norm(N-Nh)),residual_normal_to_required_radial_vector=fmax(norm(pred-true[1])),
            needed_fraction_speed_range=[fmin(b),fmax(b)],needed_angular_speed_range=[fmin(g),fmax(g)],
            residual_normal_acceleration_after_tangent_registration=fmax(abs(S.dot(N,drift))),
            required_second_parameter_speed_peak=fmax(norm(acc)),original_circumference_radius=float(norm(true[2]).mean())))
    return out
def cloud(D,n):
    u=S.tau*np.arange(n)/n;arc=D['arc'];nodes=D['disk_nodes']
    ix=np.unique(np.linspace(1,len(arc)-1,min(26,len(arc)-1)).astype(int))
    X=[];N=[]
    for q in ix:
        p,t,v,*_=S.sample(nodes[q],u)
        X.append(p);N.append(unit(np.cross(t,v)))
    X.append(np.array([[0.,0.,float(D['height'])]]));N.append(np.array([[0.,0.,1.]]))
    p,t,v,*_=S.sample(D['rim'][0],u);X.append(p);N.append(unit(np.cross(v,t)))
    return np.concatenate(X),np.concatenate(N)
def contacts(X,N,F,NF,r):
    def mirror(A):return A*np.array([1.,1.,-1.])
    P=np.r_[X,F];V=np.r_[N,NF];P=np.r_[P,mirror(P)];V=np.r_[V,mirror(V)]
    tree=cKDTree(P);out=[]
    for sign in [-1,1]:
        d,j=tree.query(P+sign*r*V);i=int(np.argmin(d))
        out.append(dict(sign=sign,penetration=float(r-d[i]),source=i,target=int(j[i]),source_is_lower_mirror=bool(i>=len(P)//2)))
    return out
def read(model,c,hard,layout,full=False,frozen=None):
    nr,nu,off=layout
    xx=np.unique(np.r_[0.,1.,.001,.006,.014,.98,.994,.999,(np.arange(nr)+.5)/nr])
    uu=S.tau*(np.arange(nu)+off)/nu;x,u=np.meshgrid(xx,uu,indexing='ij');x=x.ravel();u=u.ravel()
    Q,C,six,a,phiu=pull(model,x,u,c)
    X,T,U,A,M,D=six
    cross=np.cross(U,T);area=norm(cross);N=unit(cross)
    E=S.dot(T,T);F=S.dot(T,U);G=S.dot(U,U);det=np.maximum(area**2,1e-32)
    b0=-S.dot(N,A);b1=-S.dot(N,M);b2=-S.dot(N,D)
    mean=(b0*G-2*b1*F+b2*E)/(2*det);K=(b0*b2-b1*b1)/det
    cur=abs(mean)+np.sqrt(np.maximum(0.,mean*mean-K));pk=int(np.argmax(cur))
    e=E.reshape(-1,nu).mean(1);g=G.reshape(-1,nu).mean(1);den=area.reshape(-1,nu).mean(1)
    # New diagnostic profiles from the two complete material traces on each sampled latitude.
    def error(ee,gg):
        vv=E/np.repeat(ee,nu);ww=G/np.repeat(gg,nu);zz=F/np.repeat(np.sqrt(ee*gg),nu)
        return abs((vv+ww)/2-1)+np.hypot((vv-ww)/2,zz)
    err=error(e,g)
    ok=np.all(np.isfinite(Q),axis=(1,2));ev=np.linalg.eigvalsh(Q[ok]) if np.any(ok) else np.zeros((1,2))
    r=model.r;v=fmax(norm(C));pks=[float(x[pk]),float(u[pk])]
    direct=Q[ok]+r*np.eye(2);re=np.linalg.eigvalsh(direct)
    eigmax=np.max(1/np.maximum(np.abs(re),1e-14),axis=1)
    q=model.rims
    ZZ=Q if full else None
    result=dict(grid=[len(xx),nu,off],positions=len(X),minimum_area=fmin(area),maximum_origin_radius=fmax(norm(X)),
             maximum_center_radius=v,min_signed_contracted_radius=fmin(ev[:,0]),minimum_absolute_physical_radius=fmin(abs(re)),
             singular_radius_matrix_count=int(len(x)-np.sum(ok)),maximum_abs_principal=fmax(cur),peak=xu(pks),
             maximum_abs_gaussian=fmax(abs(K)),max_principal_from_radius=fmax(eigmax),positive_parameter_angle=fmin(phiu),
             local_ring_RMS_gram=fmax(err),latitude_phase_error=phase(E,F,G,nu),
             minimum_sample_area_ratio=fmin(area/np.repeat(np.maximum(np.sqrt(e*g),1e-15),nu)),
             empirical_radial_length=float(np.trapezoid(np.sqrt(e),xx)),minimum_physical_z=fmin(X[:,2]),
             minimum_of_both_signed_fiber_heights=fmin(X[:,2]-r*abs(N[:,2])))
    if isinstance(model,H.Centers):
        vals,_=model.geometry(x,a,c,False);result['linear_concavity_and_horizontal_radius']=vals.min(axis=0).tolist()
    if frozen is not None:
        xe,ee,gg=frozen
        result['frozen_same_clock_gram']=fmax(error(np.interp(xx,xe,ee),np.interp(xx,xe,gg)))
    if full:
        result['ordered_balls_annulus_sampled_disk_lower_rim_and_mirrors']=contacts(X,N,*hard,r)
        result['signed_flow_dot_at_both_offsets']=flow(X,N,r)
    return result,dict(fraction=xx,u=uu,six=six.reshape(6,len(xx),nu,3),Q=ZZ,
                       reference_A=e,reference_G=g,reference_area=den)
def xu(v):return v
def flow(X,N,r):
    A=np.array([1.,1.,.23])
    return [fmin(S.dot(N,(X+sg*r*N)*A)) for sg in [-1,1]]
def phase(e,f,g,nu):
    # For each latitude compare the complete Gram forms in every pair of its divided angular subgrid.
    E,F,G=(v.reshape(-1,nu) for v in (e,f,g));best=0.
    de=np.maximum(E*G-F*F,1e-30)
    for j in range(nu):
        tr=(E[:,j,None]*G+G[:,j,None]*E-2*F[:,j,None]*F)/de[:,j,None]
        det=de/de[:,j,None];root=tr/2+np.sqrt(np.maximum(0.,tr*tr/4-det))
        best=max(best,fmax(root-1))
    return best
def write_json(path,a):
    t=path.with_suffix('.tmp');t.write_text(json.dumps(a,separators=(',',':'),allow_nan=False)+'\n');t.replace(path)
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap=ap.parse_args();cfg=json.loads(ap.config.read_bytes());opt=cfg['operator'];out=ap.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='start',seed=None,stages=[],counts=dict(new_lp=0,new_fractions=0,new_exact_entropies=0),old_lp=0,old_support_fits=0)
    def save():doc['inner_ns']=time.perf_counter_ns()-start;write_json(out/'summary.json',doc)
    def snapshot(name,**v):
        path=out/name;np.savez_compressed(path,**v);data=path.read_bytes()
        return dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    def verified(k):
        pin=cfg['port'][k];path=ap.input/'port'/pin['name'];data=path.read_bytes()
        if len(data)!=pin['bytes'] or hashlib.sha256(data).hexdigest()!=pin['sha256']:raise ValueError('Parent identity changed')
        if k=='summary':return json.loads(data)
        with np.load(path,allow_pickle=False) as N:return {z:N[z] for z in N.files}
    save()
    try:
        old=verified('summary');D=verified('selected');r=float(Fraction(old['auxiliary_radius']))
        if not old['complete_left_self_and_curvature'] or not old['hull_origin_under_five_r'] or old['selected_port']!=cfg['port']['selected'] or int(D['quarter'])!=old['quarter']:raise ValueError('Wrong two-rim support and disk')
        doc.update(status='direct support',seed=old['selected_port'],scale=float(D['scale']),parent_height=float(D['height']),
                   receiver_cut=float(D['cut']),auxiliary_radius=r,form='New complete worlds, in the original longitude inherited from each material mouth. Numerical rings estimate diagonal rotational profiles; neither these nor a small Gram norm would certify a true global metric.')
        common=None
        for hh in opt['heights']:
            Z={k:v.copy() for k,v in D.items()};dh=hh-float(Z['height']);Z['height']=np.array(hh);Z['rim'][1,0,0,2]+=dh
            Z['disk_nodes'][:,0,0,2]+=dh
            hard=cloud(Z,opt['hard_angles']);ends=Z['rim']
            for kind in opt['models']:
                cc={**opt,'cubic_base':kind=='horizontal_cubic'}
                model=(H.Centers if kind.startswith('horizontal') else S.Support)(ends,r,opt['boundary_angles'],cc)
                c=model.zeros()
                if kind=='entropy':
                    model=H.Entropy(model,hard[0]-r*hard[1],opt['temperature'])
                    doc['counts']['new_exact_entropies']+=1
                d=dict(model=kind,height=hh,original_pose_height_change=dh,operator=(model.info if hasattr(model,'info') else {'temperature':model.temp,'actual_rolled_sources':len(model.centers)}),steps=[])
                doc['stages'].append(d);save()
                initial,dat=read(model,c,hard,opt['work'],False,common);d['initial']=initial
                if common is None:
                    common=(dat['fraction'],dat['reference_A'],dat['reference_G']);d['frozen_new_finite_reference']=snapshot('new-wide-meridian-and-circumference-table.npz',fraction=common[0],A=common[1],G=common[2])
                def score(readout):
                    # Exact centered fields have separate concavity and horizontal-radius defects throughout each finite work grid.
                    if 'linear_concavity_and_horizontal_radius' in readout:
                        v=np.array(readout['linear_concavity_and_horizontal_radius'])
                        return float(np.dot(opt['convexity_weights'],np.maximum(np.array(opt['convexity_floors'])-v,0.))+opt['origin_weight']*max(0.,readout['maximum_center_radius']-opt['center_budget']))
                    return max(0.,opt['strict_radius_margin']-readout['min_signed_contracted_radius'])+opt['origin_weight']*max(0.,readout['maximum_center_radius']-opt['center_budget'])
                if kind!='entropy':
                    for j in range(len(opt['solver_grid'])):
                        step,report=model.solve(c,opt,j)
                        stage=dict(lp=report,candidates=[]);d['steps'].append(stage);doc['counts']['new_lp']+=1;save()
                        if step is None:continue
                        best=score(initial);chosen=None;bestread=initial
                        for f in opt['fractions']:
                            try:
                                br,_=read(model,c+f*step,hard,opt['work'],False,common);value=score(br)
                                stage['candidates'].append(dict(fraction=f,selection_score=value,field=br))
                                if value<best:best=value;chosen=f;bestread=br
                            except (ValueError,np.linalg.LinAlgError) as err:stage['candidates'].append(dict(fraction=f,error=repr(err)))
                            doc['counts']['new_fractions']+=1
                        stage['accepted']=chosen
                        if chosen is not None:c=c+chosen*step;initial=bestread
                        save()
                state=dict(c=c,rim=ends,height=hh,scale=Z['scale'],cut=Z['cut'],entropy_temperature=opt['temperature'])
                if kind=='entropy':state['entropy_contracted_centers']=model.centers
                d['controls']=snapshot('direct-wide-support-%g-%s.npz'%(hh,kind),**state)
                d['rim_jets']=compare_ports(model,c,ends,opt['hard_angles']);d['held']=[]
                for k,lay in enumerate(opt['held']):
                    br,field=read(model,c,hard,lay,True,common)
                    br['file']=snapshot('wide-direct-support-%g-%s-held-%d.npz'%(hh,kind,k),**field)
                    d['held'].append(br);save()
        doc['status']='complete';save()
    except BaseException as exc:doc['status']='failure';doc['error']=repr(exc);save();raise
if __name__=='__main__':main()
