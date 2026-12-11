"""Change both position and tangent plane at an actual candidate displacement maximum."""
import sys,json,math
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_move_both_opposite_hu_caps_across_the_slab_and_test_a_common_rigid_motion_on_the_actual_material_marks as old


def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-15)


def basis(a):
    b=np.cross(a,np.eye(3)[np.argmin(abs(a))]);b=unit(b)
    return b,np.cross(a,b)


def orient(A,B,twist):
    angle=np.arccos(np.clip(A@B,-1,1));axis=np.cross(A,B)
    if np.linalg.norm(axis)<1e-10:axis=basis(A)[0]
    else:axis=unit(axis)
    return (Rotation.from_rotvec(twist*B)*Rotation.from_rotvec(angle*axis)).as_rotvec()


def apply(z,eta,pivot,delta,rot):
    R=Rotation.from_rotvec(eta[0]*rot).as_matrix();v=(z[0]-pivot)@R.T;w=z[1:]@R.T
    d=np.cross(rot,v)
    return np.stack((pivot+v+eta[0]*delta,w[0]+eta[1]*(d+delta),w[1],
       w[2]+2*eta[1]*np.cross(rot,w[0])+eta[2]*(d+delta)+eta[1]**2*np.cross(rot,d),
       w[3]+eta[1]*np.cross(rot,w[1]),w[4]))


def main(args,experiment=None):
    velocity,*args=args
    Actual=old.module(Path(velocity),'actual_ring_velocity').Actual
    fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws,pls,init,actual,radial,out=map(Path,args)
    F,P,C,B,D,M,Ch,Med,Tw,Plate=[old.module(p,n) for p,n in zip((fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws,pls),'FPCBDMAZTL')]
    rad=D.reference(F,P,C,B,radial);ini=next(init.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    initc=np.load(ini.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(json.loads(ini.read_text())['records'])))['coefficient']
    src=next(actual.rglob('two-independent-real-inner-hu-plates-over-the-frozen-initial-sphere.json'));prior=json.loads(src.read_text())
    arc=np.load(src.parent/'physical-inner-plate-route-54.npz')
    if len(prior['records'])!=54:raise ValueError('wrong saved plate source')
    ts=arc['times'];raw=[arc[k] for k in ('co','pose','beta')];phase=float(prior['phase'][1])
    saved=next(init.parent.rglob('finite-real-latitude-velocity-installations-on-the-physical-hu-sphere.json'))
    layers=json.loads(saved.read_text())['layers']
    if len(layers)!=25:raise ValueError('expected the 25 accepted latitude fields')
    cn=np.load(next(init.parent.rglob('initial-hu-cap-net-and-all-hard-rim-distance-bounds.npz')))
    cloud=cn['xyz'];ct=cKDTree(cloud);anchors=cloud[cn['anchors']];path=cn['distances']
    out.mkdir(parents=True,exist_ok=True);report={'target_diameter_upper':2.70259,'peak_controls':[],'worlds':[],'audit':[]}
    def save():
        f=out/'actual-turned-elliptic-patch-and-its-full-moving-chiral-hu-cap.json';q=f.with_suffix('.partial');q.write_text(json.dumps(report,separators=(',',':')));q.replace(f)
    def get(n):
        circ=Med.Circles(Ch.instrument(F),F,rad,initc,n)
        circ.tags=[(k,i,p,j) for k in range(1,8) for i in range(3) for p in range(2) for j in range(7)]
        circ.angular=len(circ.tags);circ.num=circ.angular+21
        model=Actual(circ,Med,Plate,raw,ts);return model,Tw.make_price(Med,F,model,rad)
    def build(model,metric,t,rr,nu):
        coeff=model.register(t,1,layers);beta=model.interp(t,1)[2];phi=t*phase;metric.b=beta;Q=old.orientation(phi)
        ret={};uu=np.arange(nu)*2*np.pi/nu
        for r in rr:
            r=float(r);z=model.ring(r,coeff,False)@Q.T;z[0,:,2]+=.315
            clock,H,wref=metric.data(r,phi)
            ang=Med.inverse_circle(clock[0],uu+phi+Tw.frame_basis(F,r)[0]@beta)
            std=np.stack([Med.at_angle(a,ang) for a in z])
            ret[r]=(z,clock,H,wref,ang,std)
        return ret
    def foot(std,j):
        x,a,b,c,d,f=std[:,j];n=unit(np.cross(a,b));G=np.array([[a@a,a@b],[a@b,b@b]])
        mat=np.array([[n@c,n@d],[n@d,n@f]])
        return x.copy(),n,np.linalg.det(mat)/np.linalg.det(G),np.trace(np.linalg.solve(G,mat))
    rs=np.array([.012,.045,.09,.16,.24,.33,.43,.52,.63,.725,.82])
    model,metric=get(83);first=build(model,metric,0.,rs,16);last=build(model,metric,1.,rs,16)
    flag=np.sign(foot(build(model,metric,0.,[1.058],16)[1.058][-1],0)[1][2])
    tube=.270259;goal=.3*2.70259;H=.315;floor=.02932
    rho=np.sqrt(1-(1-2*(np.arange(507)+.5)/507)**2);angle=(np.arange(507)+.5)*np.pi*(3-np.sqrt(5))
    dirs=np.c_[rho*np.cos(angle),rho*np.sin(angle),1-2*(np.arange(507)+.5)/507]
    def worst_rigid(x,Y,b):
        nm=np.linalg.norm(x);ny=np.linalg.norm(Y,axis=1);aa=2*np.arcsin(b/2.70)
        def one(xp):
            angle=np.arccos(np.clip(Y@xp/np.maximum(nm*ny,1e-14),-1.,1.))
            return nm*nm+ny*ny-2*nm*ny*np.cos(np.maximum(0.,angle-aa))
        return np.minimum(one(x),one(x*[1,1,-1]))-b*b
    rims=np.c_[1.06*np.cos(np.arange(97)*2*np.pi/97),1.06*np.sin(np.arange(97)*2*np.pi/97),np.full(97,H)]
    fixed=np.vstack((rims,rims*[1,1,-1]));stats=dict(all_offsets=0,macro_and_depth=0,anchored_paths=0,elliptic_and_normal=0,all_sampled_feet=0)
    def price(rows,initial,t,ctrl,nu,field=None):
        cand,lo,hi,rot=ctrl['candidate'],ctrl['left'],ctrl['right'],np.asarray(ctrl['axis_angle'])
        rr=float(cand['r']);j=cand['j']*(nu//16)
        pivot=rows[rr][-1][0,j];delta=np.asarray(cand['translation']);sc=t*t*(3-2*t)
        xy=[];nn=[];pos=[];ni=[];nt=[];kk=[];tt=[]
        gram=focus=radial_change=0.;normal_fit=None;installed=None
        for dep,(z,clock,H0,wref,ang,std) in rows.items():
            eta=sc*old.cutoff(dep,lo,hi)
            Y=apply(z,eta,pivot,delta,rot) if field is None else field(dep,z,sc,pivot,delta,rot)
            S,w=Med.quantities(Y,clock);d=w-wref;a=(S+d*d)/H0
            gram=max(gram,float(np.max((abs(a-1)+np.sqrt((a-1)**2+4*d*d/H0))/2)))
            fc,n=old.curvature(Y,tube);focus=max(focus,fc)
            if not np.isfinite(fc):raise ArithmeticError('singular tested ring')
            xy.append(Y[0]);nn.append(flag*n)
            Z=np.stack([Med.at_angle(v,ang) for v in Y[:3]])
            Z0=initial[dep][-1];ori=flag*unit(np.cross(Z0[1],Z0[2]));current=flag*unit(np.cross(Z[1],Z[2]))
            ni.extend(ori);nt.extend(current);pos.extend(Z[0]-Z0[0])
            radial_change=max(radial_change,float(abs(np.linalg.norm(Z[0],axis=1)-np.linalg.norm(Z0[0],axis=1)).max()))
            b1=(ori*Z0[3]).sum(1);b2=(ori*Z0[4]).sum(1);b3=(ori*Z0[5]).sum(1)
            jac2=(np.cross(Z0[1],Z0[2])**2).sum(1)
            kk.extend((b1*b3-b2*b2)/jac2);tt.extend((float(dep),k) for k in range(nu))
            if dep==rr:
                installed=Z[0,j].tolist()
                normal_fit=float(current[j]@np.asarray(cand['target_normal']))
        xy=np.vstack(xy);nn=np.vstack(nn);pos=np.asarray(pos);ni=np.asarray(ni);nt=np.asarray(nt);kk=np.asarray(kk)
        q=int(np.argmax(np.linalg.norm(pos,axis=1)));dist=float(np.linalg.norm(pos[q]));e=unit(pos[q])
        tree=cKDTree(xy);steps=max(1,len(xy)//4200);sel=xy[::steps];ns=nn[::steps]
        pair,idx=tree.query(-xy,k=10);v=xy[:,None,:]+xy[idx];s2=(v*v).sum(2)
        cross=float(np.max(2*tube*abs((v*nn[:,None,:]).sum(2))/np.maximum(1e-22,s2)))
        _,idx=tree.query(sel,k=12);v=xy[idx]-sel[:,None,:];s2=(v*v).sum(2)
        near=float(np.max(np.divide(2*tube*abs((v*ns[:,None,:]).sum(2)),s2,out=np.zeros_like(s2),where=s2>1e-13)))
        _,idx=tree.query(fixed,k=13);v=xy[idx]-fixed[:,None,:];s2=(v*v).sum(2)
        hard=float(np.max(np.divide(2*tube*abs((v*nn[idx]).sum(2)),s2,out=np.zeros_like(s2),where=s2>1e-13)))
        return dict(gram=gram,focus=focus,opposite=cross,same_cap=near,fixed_rims=hard,closest_antipodal=float(pair.min()),
            minz=float(xy[:,2].min()),minimum_world_radius=float(np.linalg.norm(xy,axis=1).min()),
            minimum_outward_center_radius=float(np.linalg.norm(xy+tube*nn,axis=1).min()),maximum_radial_change=radial_change,low_cap_oriented_rolling_load=float((.27*(1.-nn[xy[:,2]<=.315,2])-(xy[xy[:,2]<=.315,2]-.02932)).max(initial=0.)),maximum_radius_at_or_above_rim=float(np.linalg.norm(xy[xy[:,2]>=.315,:2],axis=1).max(initial=0.)),maximum_material_displacement=dist,its_site=tt[q],its_initial_K=float(kk[q]),
            its_old_normal_projection=float(ni[q]@e),its_new_normal_projection=float(nt[q]@e),
            peak_normal_sum_projection=float((ni[q]+nt[q])@e),installed_mark=installed,installed_normal_dot_target=normal_fit)
    def merit(v):
        return max(v['gram'],v['focus']-1,v['opposite']-1,v['same_cap']-1,v['fixed_rims']-1,(2*tube-v['closest_antipodal'])/tube)
    if experiment is not None:return experiment(locals())
    candidates=[]
    for r in rs:
        for j in range(16):
            x,n,K,tr=foot(first[r][-1],j);n*=flag;tr*=flag
            old_y,old_n,*_=foot(last[r][-1],j);old_n*=flag
            h,i=ct.query(x)
            if h+.000003>=.54:raise ArithmeticError("the true mark is outside its initial chord neighborhood")
            upper=path[i]+.00069+2*.27*np.arcsin(min(.999999,(h+.000003)/.54))
            ls=[]
            for length in (.845,.955,1.065,1.18,1.31):
                Y=x+length*dirs;rim_rad=np.linalg.norm(Y[:,:2],axis=1)
                material=worst_rigid(x,Y,goal)
                ids=np.flatnonzero((material>0)&(Y[:,2]>=floor)&(Y[:,2]<.5)&(rim_rad<1.061))
                stats['all_offsets']+=len(Y);stats['macro_and_depth']+=len(ids)
                for ii in ids:
                    y=Y[ii];e=dirs[ii];path_loss=float(np.max(np.linalg.norm(y-anchors,axis=1)-upper))
                    if path_loss<0:stats['anchored_paths']+=1
                    # Elliptic sign is used only to design a peak. The final world will be tested at its actual sampled maximum.
                    signed=n@e
                    oriented=K>1e-6 and signed*tr>0
                    signs=(-1,) if oriented else (1,-1)
                    if K>1e-6 and not oriented:penalty=.12
                    else:penalty=0.
                    a,b=basis(e);ph=np.arange(24)*2*np.pi/24;best=None
                    ds=np.vstack((y-fixed,2*y));d2=(ds*ds).sum(1)
                    for sign in signs:
                        m=sign*signed;nn=m*e+np.sqrt(max(0.,1-m*m))*(np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*b)
                        ray=np.maximum(0.,.27*(1.-nn[:,2])-(y[2]-floor)) if y[2]<=H else np.zeros(len(nn))
                        footloss=np.max(2*tube*abs(nn@ds.T)-d2,axis=1)
                        cost=3*ray+2*np.maximum(0.,footloss)+.006*(1-nn@old_n)
                        kk=int(np.argmin(cost))
                        case=(float(cost[kk]),nn[kk],float(ray[kk]),float(footloss[kk]))
                        if best is None or case[0]<best[0]:best=case
                    if oriented and best[2]<1e-10:stats['elliptic_and_normal']+=1
                    if path_loss<0 and best[2]<1e-10 and best[3]<0 and not penalty:stats['all_sampled_feet']+=1
                    # Keep distinct signs of the initial Gaussian curvature in the shape search.
                    loss=4*max(0.,path_loss)+best[0]+penalty+.012*r+.002*length
                    ls.append((loss,dict(r=float(r),j=j,initial=x.tolist(),initial_normal=n.tolist(),initial_K=float(K),initial_trace=float(tr),
                         old_end=old_y.tolist(),old_normal=old_n.tolist(),target=y.tolist(),target_normal=best[1].tolist(),
                         translation=(y-old_y).tolist(),macro=old.macro_test(x,y),path_excess=path_loss,ray_excess=best[2],
                         hard_foot_excess=best[3],elliptic_peak=bool(oriented))))
            if ls:candidates.append(min(ls,key=lambda z:z[0]))
    if not candidates:raise ArithmeticError('no candidate reached the prescribed material threshold')
    candidates.sort(key=lambda z:z[0]);pool=[]
    for branch in (True,False):
        eligible=[q for _,q in candidates if q['elliptic_peak']==branch]
        for q in eligible:
            if all(q['r']!=s['r'] or (q['j']-s['j'])%16 not in (0,1,15) for s in pool):pool.append(q)
            if sum(v['elliptic_peak']==branch for v in pool)>=3:break
    report.update(stationary_direction_counts=stats,peak_controls=pool);save()
    print('ACTUAL INITIAL NORMAL AND COMMON FIXED RIM POSITION CONSTRAINTS',stats,[(v['r'],v['j'],v['elliptic_peak'],v['path_excess'],v['ray_excess'],v['macro']) for v in pool],flush=True)
    radii=np.unique(np.r_[rs,np.linspace(.0016,1.059,41),rad.breaks,.02,.4,.60,1.02,1.045])
    begin=build(model,metric,0.,radii,32);end=build(model,metric,1.,radii,32);items=[]
    for q in pool:
        for twist in (0.,-.42,.42):
            rot=orient(np.asarray(q['old_normal']),np.asarray(q['target_normal']),twist)
            lo=min(.93,max(.035,q['r']+.012))
            for hi in (1.018,1.053):
                ctrl=dict(candidate=q,left=lo,right=hi,axis_angle=rot.tolist(),twist=twist)
                res=price(end,begin,1.,ctrl,32);ctrl['terminal']=res;report['worlds'].append(ctrl);items.append(ctrl)
        save()
    selected=min(items,key=lambda v:merit(v['terminal']));report['selected']=selected;save()
    rr=np.unique(np.r_[radii,np.linspace(.001,1.059,82),selected['left'],selected['right'],.5*(selected['left']+selected['right']),
                       np.array(Plate.SPANS).ravel(),selected['candidate']['r']])
    W,A=get(151);base=build(W,A,0.,rr,64)
    for t in (0.,.115,.235,.355,.49,.615,.749,.86,.945,1.):
        data=build(W,A,t,rr,64);v=price(data,base,t,selected,64);report['audit'].append(dict(t=t,**v));save()
    print('ACTUAL ORIENTED DISPLACEMENT PEAK AND COMPLETE CENTRAL PAIR',len(items),selected['candidate'],selected['axis_angle'],
          {k:max(v[k] for v in report['audit']) for k in ('gram','focus','opposite','same_cap','fixed_rims')},
          min(v['closest_antipodal'] for v in report['audit']),report['audit'][-1],flush=True)


if __name__=='__main__':main(sys.argv[1:])
