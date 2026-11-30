"""Recover a single refinable position field and make finite coefficient steps against the actual returned C shape."""
import numpy as np
from r940c_polynomial_planar_collar_and_complete_material_disk_coordinates import (
    TOTAL,physical_labels,disk_coordinate)
from r940c_refinable_quintic_positions_on_one_complete_material_disk import Body,xy_jet
from r940c_material_disk_maps_and_smooth_local_spatial_normal_shifts import to_polar
from r940c_one_meridian_coordinate_and_two_spherical_mass_maps_on_the_disk import compose
from r940c_sparse_Cartesian_position_coefficients_on_the_free_disk_and_their_complete_physical_rows import Samples,make_rules
from r940c_harmonic_disk_positions_and_true_fixed_material_spatial_recovery import (
    SavedJets,simple,error,subrule,physical_cloud,joint_geometry,fixed_support,signed_check)
from r940c_same_material_motion_and_physical_control_for_the_actual_disk import evaluate,advances,objective,spline_rows
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Source:
    def __init__(self,w):self.w=w
    def cartesian(self,z):
        x=np.linalg.norm(z,axis=1);p=np.arctan2(z[:,1],z[:,0]);out=np.zeros((len(z),6,3))
        for k,idx,t in physical_labels(x):
            good=x[idx]>1.e-9;ii=idx[good];tt=t[good]
            if len(ii):
                Y=self.w.six(k,tt,p[ii]);u,ut,utt=disk_coordinate(k,tt)
                yy=Y.copy();yy[:,1]=Y[:,1]/ut[:,None]
                yy[:,3]=Y[:,3]/ut[:,None]**2-Y[:,1]*(utt/ut**3)[:,None];yy[:,4]=Y[:,4]/ut[:,None]
                R,P=to_polar(xy_jet(z[ii]));out[ii]=compose(yy,R,P)
            if np.any(~good):
                if k!='lower-flat':raise ArithmeticError('the planar polar expansion is only available at the lower pole')
                aa=np.pi*np.array([0.,.5,.25,.75]);Y=self.w.six(k,np.zeros(4),aa)
                p0=Y[0,0];dx,dy=TOTAL*Y[:2,1];dxx,dyy=TOTAL**2*Y[:2,3]
                off=TOTAL**2*Y[2,3]-(dxx+dyy)/2
                r=max(np.max(abs(Y[:,0]-p0)),np.max(abs(TOTAL**2*Y[3,3]-(dxx+dyy)/2+off)))
                if r>1e-6:raise ArithmeticError('the current physical lower pole does not resolve one Cartesian Hessian')
                out[idx[~good]]=np.stack((p0,dx,dy,dxx,off,dyy))
        return out


class Residual:
    def __init__(self,w,source,new,fraction):
        self.w=w;self.old=source;self.new=new;self.fraction=fraction;self.preview=None
    def six(self,k,t,p):
        v=self.new.six(k,t,p)
        if self.fraction==1.:return v
        return v+(1-self.fraction)*(self.w.six(k,t,p)-self.old.six(k,t,p))


class Fixed:
    def __init__(self,z,Y):self.z=z;self.Y=Y
    def cartesian(self,z):
        if not np.array_equal(z,self.z):raise ValueError('wrong tensor-product model grid')
        return self.Y


def retention(w,old,new,a):
    return new if a==1. else Residual(w,old,new,a)


def directional(M,body,tag):
    n=M.n;d=np.zeros((2*n+9,2*n+9,3))
    k=np.arange(2*n+9);i,j=np.meshgrid(k,k,indexing='ij')
    for a in range(3):
        d[:,:,a]=.03*np.sin(.52*i+.67*j+.4*a)*np.cos(.36*j-.21*i-.52*a)
    flat=d.reshape(-1,3).T.ravel();s=1.2e-5
    take=np.unique(np.r_[np.linspace(0,len(M.z)-1,27,dtype=int),np.argsort(M.ext)[-8:],
                         np.argsort(np.max(M.signed,axis=1))[-9:]])
    norm=M.gauge[take];z=M.z[take];Y0=M.six[take]
    extra=body.cartesian(z);forms=[];cur=[]
    from r940c_exact_spherical_latitude_twists_and_principal_curvature_rate_intervals import eig
    for sign in (-1,1):
        q=body.plus(n,sign*s*d);y=Y0+q.cartesian(z)-extra;T=y[:,1:3];G=norm@T
        h=G@G.swapaxes(1,2);forms.append(np.column_stack((h[:,0,0],np.sqrt(2.)*h[:,0,1],h[:,1,1])))
        cr=np.cross(T[:,0],T[:,1]);unit=cr/np.linalg.norm(cr,axis=1)[:,None]
        b=np.einsum('nid,nd->ni',y[:,3:],unit)[:,[0,1,1,2]].reshape(-1,2,2);kk,_=eig(b,T@T.swapaxes(1,2))
        cur.append(np.column_stack((-kk[:,0],kk[:,1]))*M.tau)
    g=np.column_stack([a[take]@flat for a in M.J]);v=np.column_stack([a[take]@flat for a in M.Jk])
    diff=lambda a,b:float(np.max(abs(a-b)/np.maximum(1.,abs(b)),initial=0.))
    cover=np.abs(M.k[take,1]-M.k[take,0])>1e-5
    return dict(three_Gram=diff((forms[1]-forms[0])/(2*s),g),signed_shape=diff(((cur[1]-cur[0])/(2*s))[cover],v[cover]),
                sites=len(take),nonrepeated=int(sum(cover)),material_fraction=tag)


@measured('C_full_cartesian_disk_transfer_at_two_resolutions_and_current_actual_Gauss_fields')
def propose(w,rows,geo,level):
    n=128 if level==0 else 256
    base=w if isinstance(w,Body) else Body.sample(w,n);n=base.n
    z=make_rules(rows,27+4*level,.279);Y=base.cartesian(z);raw=Y if isinstance(w,Body) else Source(w).cartesian(z)
    distance=[float(np.max(np.linalg.norm(raw[:,i]-Y[:,i],axis=1))) for i in range(6)]
    old=None;rich=[]
    if not isinstance(w,Body):
        old=Body.sample(w,n//2)
        rich=[float(np.max(np.linalg.norm(a-b,axis=1))) for a,b in zip(old.cartesian(z).transpose(1,0,2),Y.transpose(1,0,2),strict=True)]
    proposals=[];trace=[]
    zero=np.zeros((2*n+9,2*n+9,3));offers=[(base,1.,0,zero,None)]
    for a in ((1.,) if isinstance(w,Body) else (0.,1.)):
        current=Fixed(z,Y+(1-a)*(raw-Y))
        for coarse in ((8,16) if level==0 else (16,32)):
            M=Samples(current,z,coarse,geo['tau']);M.material_alignment=spline_rows(base if a else w,geo,coarse);check=directional(M,base,a)
            rec=dict(signed_check=check,coarse=coarse,fraction=a,systems=[]);trace.append(rec)
            if not np.isfinite(check['three_Gram']+check['signed_shape']) or max(check['three_Gram'],check['signed_shape'])>.0007:
                continue
            for pk,cv,be,da in ((3,1.1,.012,.0015),(6,2.7,.007,.0008),(5,.26,.016,.0012)):
                delta,meta=M.solve(geo,pk,cv,be,da);item=len(rec['systems']);rec['systems'].append(meta)
                for gain in (1.,.5,.23,.095,.035,.012):
                    update=gain*delta;score=M.scores(update)
                    if score is not None:
                        proposals.append((score,a,coarse,update,(len(trace)-1,item,gain)))
    rank=lambda t:(max(0.,t[0]['curvature_ratio']-.995)+1.25*t[0]['eta']+.04*t[0]['rms'])
    order=sorted(range(len(proposals)),key=lambda i:rank(proposals[i]))
    selected=order[:7]
    for a in (0.,1.):
        for key in ('eta','curvature_ratio'):
            entries=[i for i in order if proposals[i][1]==a]
            if entries:
                i=min(entries,key=lambda j:proposals[j][0][key])
                if i not in selected:selected.append(i)
    for i in selected:
        s,a,n0,d,id0=proposals[i];offers.append((base.plus(n0,d),a,n0,d,dict(model=s,label=id0)))
    return base,offers,dict(fine_resolution=n,transfer_six_on_original_sites=distance,
            comparison_with_lower_resolution=rich,finite_directions=len(proposals),systems=trace)


@measured('C_refinable_Cartesian_candidates_directly_replayed_on_all_original_material_and_geometric_rules')
def compare(w,base,offers,grids,rows,geom,c):
    current_eta=error(rows);small=[subrule(grids,rows)];cached=SavedJets(w,grids+small);cbase=SavedJets(base,grids+small)
    before=geom['curvature_ratio'];record=[];rank=[]
    for i,(new,a,n,d,info) in enumerate(offers):
        candidate=retention(cached,cbase,new,a)
        r=simple(candidate,small)[0];v=r['max_principal']*geom['tau']
        record.append(dict(index=i,fraction=a,resolution=n,model=info,screen=r))
        if r['eta']<=current_eta+.004 and v<=max(1.001,before+.004):
            rank.append((max(0.,v-.994)+1.3*r['eta'],i))
    chosen=[i for _,i in sorted(rank)[:5]]
    for a in (0.,1.):
        i=next((i for _,i in sorted(rank) if offers[i][1]==a),None)
        if i is not None and i not in chosen:chosen.append(i)
    tested=[];win=None
    for i in chosen:
        new,a,n,d,info=offers[i];cand=retention(cached,cbase,new,a)
        rr=simple(cand,grids);eta=error(rr);r=dict(index=i,eta=eta,model=info,peak=max(rr,key=lambda y:y['eta']));tested.append(r)
        if eta>current_eta+.0018:continue
        g=evaluate(cand,rr,121);r['geometry']=g;k=g['curvature_ratio']
        if not advances(current_eta,geom,eta,g):continue
        fd=signed_check(cand);r['two_real_jets']=fd
        if not all(np.isfinite(x['max']) and x['max']<.0008 for x in fd):continue
        key=(not g['finite_pass'],objective(eta,g))
        if win is None or key<win[0]:win=(key,cand,rr,g,a,new,r)
    return win,record,tested
